import math

TIP_IDS = [4, 8, 12, 16, 20]

def _dist(p1, p2):
    return math.hypot(p1[0]-p2[0], p1[1]-p2[1])

def hand_scale(landmarks):
    # Use wrist(0) to middle MCP(9) as a robust scale
    p0 = landmarks[0]
    p9 = landmarks[9]
    return _dist(p0, p9) + 1e-6

def fingers_up(landmarks):
    # landmarks: list of (x,y) in normalized image coords (0..1)
    up = [0,0,0,0,0]  # thumb, index, middle, ring, pinky
    # Heuristic: finger is up if tip y significantly above PIP y (lower y = higher on image)
    # Note: image origin (0,0) top-left -> smaller y means "up"
    # Thumb uses x comparison (since it's horizontal) relative to IP (3) vs CMC (1)
    # This is rough but practical.
    # Thumb
    up[0] = 1 if landmarks[4][0] < landmarks[3][0] else 0  # for right hand in mirrored webcam; acceptable heuristic
    # Others
    up[1] = 1 if landmarks[8][1] < landmarks[6][1] else 0
    up[2] = 1 if landmarks[12][1] < landmarks[10][1] else 0
    up[3] = 1 if landmarks[16][1] < landmarks[14][1] else 0
    up[4] = 1 if landmarks[20][1] < landmarks[18][1] else 0
    return up

def pinch_ratio(landmarks, a_tip=8, b_tip=4):
    s = hand_scale(landmarks)
    a = landmarks[a_tip]; b = landmarks[b_tip]
    return _dist(a, b) / s

def middle_thumb_pinch_ratio(landmarks):
    return pinch_ratio(landmarks, a_tip=12, b_tip=4)

def pointer_point(landmarks):
    # return index finger tip coords (x,y) in normalized [0,1]
    return landmarks[8]

def scroll_signal(prev_y, cur_y, deadzone=0.008, gain=900):
    dy = cur_y - prev_y
    if abs(dy) < deadzone:
        return 0
    return int(dy * gain)
