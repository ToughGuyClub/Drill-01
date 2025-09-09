import turtle
import random

turtle.shape('turtle')
turtle.goto(0,50)
while True:
    turtle.setheading(random.randint(0,30))
    turtle.forward(random.randint(10,50))
    turtle.stamp()