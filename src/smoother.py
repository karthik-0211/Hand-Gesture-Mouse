class EmaSmoother:
    """
    Simple exponential moving average smoother for 2D points.
    """
    def __init__(self, beta=0.25):
        self.beta = float(beta)
        self._pt = None

    def reset(self):
        self._pt = None

    def update(self, x, y):
        if self._pt is None:
            self._pt = (float(x), float(y))
            return self._pt
        px, py = self._pt
        nx = self.beta * px + (1 - self.beta) * float(x)
        ny = self.beta * py + (1 - self.beta) * float(y)
        self._pt = (nx, ny)
        return self._pt
