import turtle
import math
import random

screen = turtle.Screen()
screen.bgcolor("midnightblue")
screen.tracer(0)

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

def tree(length, depth):

    if depth == 0:
        return

    t.color(random.choice(["green", "forestgreen", "seagreen"]))
    t.width(depth)
    t.forward(length)

    pos = t.position()
    angle = t.heading()

    # Left branch
    t.left(math.pi * 0.15 * 180 / math.pi)
    tree(length * 0.7, depth - 1)

    # Right branch
    t.penup()
    t.goto(pos)
    t.setheading(angle)
    t.pendown()

    t.right(math.pi * 0.15 * 180 / math.pi)
    tree(length * 0.7, depth - 1)

    # Return
    t.penup()
    t.goto(pos)
    t.setheading(angle)
    t.pendown()
    t.backward(length)


t.penup()
t.goto(0, -280)
t.setheading(90)
t.pendown()

tree(100, 10)

screen.update()
turtle.done()
