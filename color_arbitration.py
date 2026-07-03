import random
import turtle
from dataclasses import dataclass
from typing import List, Tuple

@dataclass
class Square:
    size: int
    color: Tuple[int, int, int]
    x: int
    y: int

    def draw(self, pen: turtle.Turtle) -> None:
        pen.penup()
        pen.goto(self.x, self.y)
        pen.pendown()
        pen.color(self.color)
        pen.fillcolor(self.color)
        pen.begin_fill()
        for _ in range(4):
            pen.forward(self.size)
            pen.right(90)
        pen.end_fill()

class SquareDrawer:
    def __init__(self, width: int = 800, height: int = 600, background: str = 'white'):
        self.width = width
        self.height = height
        self.background = background
        self.screen = turtle.Screen()
        self.screen.setup(width, height)
        self.screen.title('Random Colored Squares')
        self.screen.bgcolor(background)
        self.screen.colormode(255)
        self.pen = turtle.Turtle()
        self.pen.speed('fastest')
        self.pen.hideturtle()

    def random_color(self) -> Tuple[int, int, int]:
        return (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))

    def random_position(self, size: int) -> Tuple[int, int]:
        half_width = self.width // 2
        half_height = self.height // 2
        x = random.randint(-half_width + size, half_width - size)
        y = random.randint(-half_height + size, half_height - size)
        return x, y

    def create_squares(self, count: int) -> List[Square]:
        squares: List[Square] = []
        for _ in range(count):
            size = random.randint(30, 100)
            color = self.random_color()
            x, y = self.random_position(size)
            squares.append(Square(size=size, color=color, x=x, y=y))
        return squares

    def draw_squares(self, count: int) -> None:
        squares = self.create_squares(count)
        for square in squares:
            square.draw(self.pen)

    def run(self, count: int) -> None:
        self.draw_squares(count)
        self.screen.mainloop()


def ask_square_count(default: int = 10) -> int:
    try:
        value = int(input(f'Enter number of squares to draw (default {default}): ') or default)
        return max(1, value)
    except ValueError:
        print('Invalid input; using default value.')
        return default

if __name__ == '__main__':
    count = ask_square_count()
    drawer = SquareDrawer()
    drawer.run(count)
