import tkinter as tk
import math
from Snake import ChainSnake


class SmoothAnimation:
    def __init__(self, root):
        self.root = root
        self.root.title("Плавная анимация")

        self.canvas = tk.Canvas(root, width=800, height=800, bg="black")
        self.canvas.pack()


        self.snake = ChainSnake(400, 400)
        self.snake.init_chain(self.canvas)

        self.x_mouse_pos = 400
        self.y_mouse_pos = 400


        self.update()

    def get_mouse_pos(self, event):
        self.x_mouse_pos = event.x
        self.y_mouse_pos = event.y
        print(self.x_mouse_pos, self.y_mouse_pos)

    def update(self):

        self.canvas.bind("<Button-1>", self.get_mouse_pos)

        self.snake.update(self.x_mouse_pos, self.y_mouse_pos)
        self.snake.draw(self.canvas)


        # Продолжаем анимацию
        self.root.after(30, self.update)  # ~33 FPS


if __name__ == "__main__":
    root = tk.Tk()
    app = SmoothAnimation(root)
    root.mainloop()