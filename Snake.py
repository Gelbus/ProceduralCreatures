import tkinter
from tkinter import Canvas

from BaseCreature import *


class CircleChainLink(BaseChainLink):
    def __init__(self, x: int, y: int, speed: int, r: int):
        super().__init__(x, y, speed)
        self.r = r
        self.figure = None

    def init_link(self, x_prev: int, y_prev: int, r_prev: int):
        self.x = x_prev - self.r - r_prev
        # self.y = y_prev - self.r - r_prev

    def init_figure(self, canvas: tk.Canvas):
        self.figure = canvas.create_oval(
            self.x - self.r,
            self.y - self.r,
            self.x + self.r,
            self.y + self.r,
            fill='red'
            )

    def draw(self, canvas: tk.Canvas) -> None:
        canvas.move(self.figure, self.dx, self.dy)


class ChainSnake(BaseChainCreature):
    def __init__(self, x, y):
        super().__init__(x, y)
        self.x = x
        self.y = y
        self.speed = 10
        self.chain: List[BaseChainLink] = []

    def init_chain(self, canvas: tk.Canvas):
        self.chain = [
            CircleChainLink(self.x, self.y, self.speed, 30),
            CircleChainLink(self.x, self.y, self.speed, 25),
            CircleChainLink(self.x, self.y, self.speed, 20),
            CircleChainLink(self.x, self.y, self.speed, 20),
            CircleChainLink(self.x, self.y, self.speed, 15),
            CircleChainLink(self.x, self.y, self.speed, 10),
            CircleChainLink(self.x, self.y, self.speed, 10),
            CircleChainLink(self.x, self.y, self.speed, 5),
            CircleChainLink(self.x, self.y, self.speed, 5),
            CircleChainLink(self.x, self.y, self.speed, 5),
        ]
        for i in range(1, len(self.chain)):
            self.chain[i].init_link(
                self.chain[i - 1].x,
                self.chain[i - 1].y,
                self.chain[i - 1].r,
            )
        for link in self.chain:
            link.init_figure(canvas)


    def update(self, x_target: int, y_target: int) -> None:
        if x_target == self.chain[0].x and y_target == self.chain[0].y:
            self.is_moving = False
            return

        self.is_moving = True
        self.chain[0].update(x_target, y_target)
        for i in range(1, len(self.chain)):
            self.chain[i].update(
                self.chain[i - 1].x,
                self.chain[i - 1].y
            )

    def draw(self, canvas: tk.Canvas) -> None:
        if self.is_moving:
            for link in self.chain:
                link.draw(canvas)
