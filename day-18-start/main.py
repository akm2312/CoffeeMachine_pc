import turtle
from turtle import Turtle, Screen
import random
tim = Turtle()
tim.shape("turtle")
turtle.colormode(255)
# turtle.pensize(10)
# tim.width(5)
colours = ["CornflowerBlue", "DarkOrchid", "IndianRed", "DeepSkyBlue", "LightSeaGreen", "wheat", "SlateGray", "SeaGreen"]
directions = [0, 90, 180, 270]
tim.pensize(5)
tim.speed("fastest")
def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    color = (r, g, b)
    return color

for _ in range(100):
    # tim.color(random.choice(colours))
    tim.color(random_color())
    tim.forward(30)
    tim.setheading(random.choice(directions))


#-
# side=3
# def draw_shape(num_sides):
#     angle = 360 / num_sides
#     for _ in range(num_sides):
#         tim.forward(100)
#         tim.right(angle)
#
# for shape_side in range(3, 11):
#     r = random.randint(0, 255)
#     g = random.randint(0, 255)
#     b = random.randint(0, 255)
#     tim.pencolor(r, g, b)
#     draw_shape(shape_side)

# for _ in range(6):
#     r = random.randint(0, 255)
#     g = random.randint(0, 255)
#     b = random.randint(0, 255)
#     tim.pencolor(r, g, b)
#     for _ in range(side):
#         move()
#     side += 1

# tim.forward(100)
# tim.right(360 / side)
# tim.forward(100)
# tim.right(360 / side)
# tim.forward(100)
# tim.right(360/side)
# tim.forward(100)
# side = side+1
# tim.right(360 / side)
# tim.forward(100)
# tim.right(360 / side)
# tim.forward(100)
# tim.right(360/side)
# tim.forward(100)
# tim.right(360/side)
# tim.forward(100)

# for _ in range(2):
#     for i in range(side):
#         tim.forward(100)
#         tim.right(360/side)
#         tim.forward(100)
#         tim.right(360/side)



        # side +=1


# for _ in range(4):
#     tim.forward(100)
#     tim.left(90)
# timmy_the_turtle.forward(100)
# timmy_the_turtle.right(90)
# timmy_the_turtle.forward(100)
# timmy_the_turtle.right(90)
# timmy_the_turtle.forward(100)





screen = Screen()
screen.exitonclick()