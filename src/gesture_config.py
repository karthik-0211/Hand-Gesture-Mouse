# Tweakable parameters for gesture detection & cursor feel

# General
MAX_NUM_HANDS = 1
MIN_DETECTION_CONFIDENCE = 0.6
MIN_TRACKING_CONFIDENCE = 0.6

# Pointer mapping
ACTIVE_REGION = 0.85   # fraction of the camera frame (crop inward to reduce edge jitter)
POINTER_SENSITIVITY = 1.15  # >1 moves faster, <1 slower
EMA_BETA = 0.25        # 0..1, higher = more smoothing (more lag)

# Pinch thresholds (relative to hand scale)
PINCH_PRESS_RATIO = 0.28   # <= this starts a click/drag (index-thumb)
PINCH_RELEASE_RATIO = 0.34 # >= this releases
RIGHT_PINCH_RATIO = 0.30   # middle-thumb right click

# Drag logic
DRAG_MIN_HOLD_MS = 180     # pinch duration before we start treating as drag

# Scroll
SCROLL_GAIN = 900          # multiplier converting normalized vertical delta to scroll amount
SCROLL_DEADZONE = 0.008    # ignore tiny scroll jitters

# Visualization
DRAW_LANDMARKS = True
SHOW_FPS = True
