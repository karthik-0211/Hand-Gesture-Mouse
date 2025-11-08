import cv2
import time
import numpy as np

from gesture_config import (
    MAX_NUM_HANDS, MIN_DETECTION_CONFIDENCE, MIN_TRACKING_CONFIDENCE,
    ACTIVE_REGION, POINTER_SENSITIVITY, EMA_BETA,
    PINCH_PRESS_RATIO, PINCH_RELEASE_RATIO, RIGHT_PINCH_RATIO,
    DRAG_MIN_HOLD_MS, SCROLL_GAIN, SCROLL_DEADZONE,
    DRAW_LANDMARKS, SHOW_FPS,
)
from smoother import EmaSmoother
from hand_tracking import HandTracker
from gestures import fingers_up, pinch_ratio, middle_thumb_pinch_ratio, pointer_point, scroll_signal
from mouse_controller import MouseController

def clamp(val, lo, hi):
    return max(lo, min(hi, val))

def map_to_active_region(x, y, region=0.85):
    # Crop to a centered square region to reduce edge jitter; then re-normalize to 0..1
    margin = (1.0 - region) / 2.0
    x = clamp((x - margin) / region, 0.0, 1.0)
    y = clamp((y - margin) / region, 0.0, 1.0)
    return x, y

def draw_hud(frame, state):
    h, w = frame.shape[:2]
    x0, y0 = 10, 20
    line = 22
    for i, (k, v) in enumerate(state.items()):
        txt = f"{k}: {v}"
        cv2.putText(frame, txt, (x0, y0 + i*line), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (50,230,50), 2, cv2.LINE_AA)

def landmark_list(results, img_w, img_h):
    # Return first hand as list of (x,y) normalized coords
    if not results.multi_hand_landmarks:
        return None
    lm = results.multi_hand_landmarks[0].landmark
    pts = [(p.x, p.y) for p in lm]
    return pts

def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise RuntimeError("Cannot open webcam 0")

    tracker = HandTracker(MAX_NUM_HANDS, MIN_DETECTION_CONFIDENCE, MIN_TRACKING_CONFIDENCE)
    mouse = MouseController(POINTER_SENSITIVITY)
    smooth = EmaSmoother(beta=EMA_BETA)

    last_time = time.time()
    fps = 0.0

    pinch_down = False
    pinch_ts = 0.0
    prev_index_y = None
    mode = "Pointer"  # or "Scroll" while two-fingers up

    while True:
        ok, frame = cap.read()
        if not ok:
            break

        frame = cv2.flip(frame, 1)  # mirror for natural control
        h, w = frame.shape[:2]
        results = tracker.process(frame)

        # Visualization of landmarks
        if DRAW_LANDMARKS:
            tracker.draw(frame, results)

        lmlist = landmark_list(results, w, h)

        right_click_triggered = False
        left_click_triggered = False

        if lmlist:
            # Gesture states
            up = fingers_up(lmlist)
            idx_up, mid_up = up[1], up[2]

            # Determine pointer or scroll mode
            if idx_up and mid_up:
                mode = "Scroll"
            else:
                mode = "Pointer"

            # Right click via middle-thumb pinch
            rratio = middle_thumb_pinch_ratio(lmlist)
            if rratio <= RIGHT_PINCH_RATIO:
                right_click_triggered = True

            # Pinch for left-click/drag
            ratio = pinch_ratio(lmlist)  # index-thumb
            now = time.time()

            if not pinch_down and ratio <= PINCH_PRESS_RATIO:
                pinch_down = True
                pinch_ts = now
                # Quick tap treated as click if released soon
            elif pinch_down and ratio >= PINCH_RELEASE_RATIO:
                # Release
                hold_ms = (now - pinch_ts) * 1000.0
                if hold_ms < DRAG_MIN_HOLD_MS:
                    left_click_triggered = True
                else:
                    mouse.end_drag()
                pinch_down = False

            # Pointer / Scroll actions
            idx_x, idx_y = pointer_point(lmlist)
            idx_x, idx_y = map_to_active_region(idx_x, idx_y, ACTIVE_REGION)
            sx, sy = smooth.update(idx_x, idx_y)

            if mode == "Pointer":
                mouse.move(sx, sy)
                if pinch_down:
                    # After minimum hold, engage drag
                    hold_ms = (now - pinch_ts) * 1000.0
                    if hold_ms >= DRAG_MIN_HOLD_MS:
                        mouse.start_drag()
            else:  # Scroll mode
                if prev_index_y is not None:
                    amt = scroll_signal(prev_index_y, sy, deadzone=SCROLL_DEADZONE, gain=SCROLL_GAIN)
                    if amt != 0:
                        mouse.scroll(-amt)  # invert for natural scrolling
                prev_index_y = sy

            # Clicks
            if left_click_triggered:
                mouse.click_left()
            if right_click_triggered:
                mouse.click_right()

            # HUD
            if SHOW_FPS:
                now2 = time.time()
                dt = now2 - last_time
                fps = 1.0 / dt if dt > 0 else fps
                last_time = now2

            hud = {
                "Mode": mode,
                "Pinch": "DOWN" if pinch_down else "UP",
                "LeftClick": "✔" if left_click_triggered else "",
                "RightClick": "✔" if right_click_triggered else "",
                "FPS": f"{fps:0.1f}",
            }
            draw_hud(frame, hud)
        else:
            # reset state when hand lost
            smooth.reset()
            prev_index_y = None
            if SHOW_FPS:
                now2 = time.time()
                dt = now2 - last_time
                fps = 1.0 / dt if dt > 0 else fps
                last_time = now2
            draw_hud(frame, {"Mode": "Idle", "FPS": f"{fps:0.1f}"})

        cv2.imshow("Gesture Mouse — Press Q to Quit", frame)
        if cv2.waitKey(1) & 0xFF in (ord('q'), ord('Q')):
            break

    mouse.end_drag()
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
