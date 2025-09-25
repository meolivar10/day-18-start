from random import randint
from turtle import Turtle, Screen

timmy_the_turtle = Turtle()

timmy_the_turtle.shape("turtle")
timmy_the_turtle.color("green")

screen = Screen()
screen.colormode(255)
timmy_the_turtle.speed(9)
def draw_shape(num_sides):
    angle = 360 / num_sides
    timmy_the_turtle.pencolor(get_line_color())
    timmy_the_turtle.width(10)
    for _ in range(num_sides):
        timmy_the_turtle.forward(100)
        timmy_the_turtle.right(angle)

def get_line_color():
    r = randint(0, 255)
    g = randint(0, 255)
    b = randint(0, 255)
    return r, g, b  #tuple Use a tuple when the values are fixed in meaning, always in the same order, and order is obvious to whoever uses the function. Yes — in Python a function can appear to return multiple values, but technically it’s returning a tuple.

for sides in range(3, 11):
    draw_shape(sides)

screen.exitonclick()