class BaseChainLink:
    def __init__(self):
        self.x = None
        self.y = None
        self.movement_direction = None

    def draw(self):
        pass


class BaseCreature:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.chain = []