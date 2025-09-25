import turtle as t
# from turtle import Turtle, Screen
from random import randint, choice
timmy_the_turtle = t.Turtle()

timmy_the_turtle.shape("turtle")
timmy_the_turtle.color("green")

screen = t.Screen()
t.colormode(255)
timmy_the_turtle.speed("fastest")

movement = ["forward", "backward", "left", "right"]

def get_line_color():
    r = randint(0, 255)
    g = randint(0, 255)
    b = randint(0, 255)
    return r, g, b  #tuple Use a tuple when the values are fixed in meaning, always in the same order, and order is obvious to whoever uses the function. Yes — in Python a function can appear to return multiple values, but technically it’s returning a tuple.

def random_walk():
    timmy_the_turtle.pencolor(get_line_color())
    timmy_the_turtle.width(10)

    walk = choice(movement)

    if walk == "forward":
        timmy_the_turtle.forward(50)
    elif walk == "backward":
        timmy_the_turtle.backward(50)
    elif walk == "right":
        timmy_the_turtle.right(90)
    elif walk == "left":
        timmy_the_turtle.left(90)



for _ in range(1000):
    random_walk()

screen.exitonclick()