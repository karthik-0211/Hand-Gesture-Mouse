# Gesture Control UI / Virtual Mouse (MediaPipe + OpenCV + PyAutoGUI)

Control your mouse with hand gestures captured from your webcam.

## Features
- **Pointer mode:** Move cursor by pointing with your **index finger**.
- **Left click / Drag:** **Pinch** (Index + Thumb). Hold pinch and move to drag; release to drop.
- **Right click:** **Middle + Thumb pinch**.
- **Scroll:** Hold **Index + Middle up** and move hand **up/down** to scroll.
- **HUD overlay:** Live finger states, FPS, and active mode.
- **Smoothing:** Exponential moving average for stable cursor movement.
- **Adaptive thresholds:** Pinch threshold scales with hand size.

## Quick Start
```bash
# 1) Create venv (optional but recommended)
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
# source .venv/bin/activate
# 2) Install deps

# 3) Run
python src/main.py
```

### Notes
- Grant screen-control permissions if macOS prompts (System Settings → Privacy & Security → Accessibility).
- On Windows, run terminal as normal admin (no special perms needed).
- If your cursor moves too fast/slow, tweak `POINTER_SENSITIVITY` in `gesture_config.py`.
- Press **Q** to quit.

## Gestures Cheat Sheet
- **Pointer:** Index finger up (others down) → Move cursor.
- **Left Click:** Index–Thumb *quick* pinch.
- **Drag:** Index–Thumb *sustained* pinch while moving.
- **Right Click:** Middle–Thumb pinch.
- **Scroll:** Index + Middle fingers up. Move vertically to scroll.

## File Structure
```
gesture_mouse/
├─ requirements.txt
├─ README.md
└─ src/
   ├─ gesture_config.py
   ├─ smoother.py
   ├─ hand_tracking.py
   ├─ gestures.py
   ├─ mouse_controller.py
   └─ main.py
```

## Interview Talking Points
- Why MediaPipe Hands over custom training (speed + robustness).
- Adaptive thresholds: using **hand scale** (wrist–MCP distance) to normalize pinch.
- Smoothing & latency tradeoffs (EMA beta).
- Coordinate mapping: camera plane → screen plane, active region & clamping.
- Failure cases: extreme lighting, occlusions, camera FOV; mitigations (gain, histogram equalization, conf thresholds).
