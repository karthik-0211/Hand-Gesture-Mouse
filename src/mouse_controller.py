import pyautogui

class MouseController:
    def __init__(self, sensitivity=1.0):
        self.screen_w, self.screen_h = pyautogui.size()
        pyautogui.FAILSAFE = False
        self.sensitivity = sensitivity
        self.dragging = False

    def to_screen(self, x_norm, y_norm):
        x = int(min(max(x_norm, 0.0), 1.0) * self.screen_w)
        y = int(min(max(y_norm, 0.0), 1.0) * self.screen_h)
        return x, y

    def move(self, x_norm, y_norm):
        x, y = self.to_screen(x_norm, y_norm)
        pyautogui.moveTo(x, y, _pause=False)

    def click_left(self):
        pyautogui.click(button="left", _pause=False)

    def click_right(self):
        pyautogui.click(button="right", _pause=False)

    def start_drag(self):
        if not self.dragging:
            pyautogui.mouseDown(button="left", _pause=False)
            self.dragging = True

    def end_drag(self):
        if self.dragging:
            pyautogui.mouseUp(button="left", _pause=False)
            self.dragging = False

    def scroll(self, amount):
        pyautogui.scroll(int(amount))
