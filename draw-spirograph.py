import turtle as t
# from turtle import Turtle, Screen
from random import randint, choice
timmy_the_turtle = t.Turtle()

timmy_the_turtle.color("green")

screen = t.Screen()
t.colormode(255)
timmy_the_turtle.speed("fastest")
timmy_the_turtle.left(180)
degree_value = 5
number_of_circles = int(360/degree_value)

def get_line_color():
    r = randint(0, 255)
    g = randint(0, 255)
    b = randint(0, 255)
    return r, g, b


def draw_circle():

    timmy_the_turtle.pencolor(get_line_color())
    timmy_the_turtle.circle(180)
    timmy_the_turtle.right(degree_value)

for _ in range(number_of_circles):
    draw_circle()

screen.exitonclick()