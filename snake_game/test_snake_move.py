from turtle import Screen, Turtle
screen=Screen()
tbl= Turtle("turtle")
tbl.color("red")

def f():
    tbl.forward(50)

screen.listen()
screen.onkey(f, "Up")
#screen.listen()




screen.exitonclick()