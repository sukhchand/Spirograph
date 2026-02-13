from turtle import Turtle, Screen, colormode
import random

timmy = Turtle()
colormode(255)
timmy.speed("fastest")
for _ in range(0, 361, 5):
    timmy.color((random.randint(0,255), random.randint(0,255), random.randint(0,255)))
    timmy.circle(100)
    timmy.setheading(timmy.heading() + 5)



my_screen = Screen()
my_screen.exitonclick()

