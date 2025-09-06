import tkinter as tk
from typing import List


class BaseChainLink:
    def __init__(self, x: int, y: int, speed: int):
        self.x = x
        self.y = y
        self.x_direction = None
        self.y_direction = None
        self.dx = 0
        self.dy = 0
        self.speed = speed


    def init_link(self, x_prev: int, y_prev: int, r_prev: int):
        pass

    def update(self, x_target: int, y_target: int) -> None:

        distance = ((x_target - self.x) ** 2 + (y_target - self.y) ** 2) ** 0.5

        if  (
                (
                abs(self.x - x_target) < self.speed and
                abs(self.y - y_target) < self.speed
                )
                or
                distance == 0
            ):
            self.x = x_target
            self.y = y_target
            self.dx = self.x - x_target
            self.dy = self.y - y_target
            return

        self.x_direction = (x_target - self.x) / distance
        self.y_direction = (y_target - self.y) / distance
        print("xy dir", self.x_direction, self.y_direction)
        print("xy pos", self.x, self.y)

        self.dx = self.speed * self.x_direction
        self.dy = self.speed * self.y_direction

        self.x += self.dx
        self.y += self.dy



    def draw(self, canvas: tk.Canvas) -> None:
        pass


class BaseChainCreature:
    def __init__(self, x: int, y:int):
        self.x: int = x
        self.y: int = y
        self.is_moving : bool = False
        self.chain: List[BaseChainLink] =  []

    def init_chain(self, canvas: tk.Canvas):
        pass

    def update(self, x_target: int, y_target: int) -> None:
        for link in self.chain:
            link.update(x_target, y_target)

    def draw(self, canvas: tk.Canvas) -> None:
        for link in self.chain:
            link.draw(canvas)


