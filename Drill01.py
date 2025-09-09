import turtle
import random

def turtle_move_w():
    turtle.setheading(90)
    turtle.forward(50)
    turtle.stamp()
def turtle_move_a():
    turtle.setheading(180)
    turtle.forward(50)
    turtle.stamp()
def turtle_move_s():
    turtle.setheading(270)
    turtle.forward(50)
    turtle.stamp()
def turtle_move_d():
    turtle.setheading(360)
    turtle.forward(50)
    turtle.stamp()
def turtle_erase():
    turtle.clear()

turtle.shape('turtle')
turtle.onkey(turtle_move_w,'w')
turtle.onkey(turtle_move_a,'a')
turtle.onkey(turtle_move_s,'s')
turtle.onkey(turtle_move_d,'d')
turtle.onkey(turtle_erase,'Escape')
turtle.listen()
turtle.listen()
turtle.mainloop()