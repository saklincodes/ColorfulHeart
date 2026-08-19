import turtle
import math
import random
import time

colors = ["red", "blue", "lime", "yellow", "cyan",
          "magenta", "orange", "pink"]

def draw_heart():
    screen = turtle.Screen()
    screen.title("Colorful Heart")
    screen.bgcolor("black")
    screen.tracer(0, 0)

    pen = turtle.Turtle()
    pen.speed(0)
    pen.hideturtle()
    pen.pensize(1)

    for index in range(120):
        pen.penup()
        pen.goto(0, 0)

        step = (math.pi * 2) / 120
        if index == 0:
            angle = 0
        else:
            side = 1 if index % 2 else -1
            angle = side * ((index + 1) // 2) * step

        x = 16 * (math.sin(angle) ** 3) * 12
        y = (13 * math.cos(angle)
             - 5 * math.cos(2 * angle)
             - 2 * math.cos(3 * angle)
             - math.cos(4 * angle)) * 12

        pen.color(random.choice(colors))
        pen.pendown()
        pen.goto(x, y)

        for _ in range(8):
            pen.forward(6)
            pen.backward(6)
            pen.right(45)

        screen.update()
        time.sleep(0.1)

    turtle.done()


if __name__ == "__main__":
    draw_heart()
