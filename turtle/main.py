# import turtle
# from turtle import Turtle, Screen
from prettytable import PrettyTable

table = PrettyTable()
# table.field_names=["Pokemon Name", "Type"]
# table.add_column("Pokemon Name", "Type")
# table.add_row(["Pikachu","Electric"])
# table.add_row(["Squirtle","Water"])
# table.add_row(["Charmander","Fire"])

table.add_column("Pokemon Name",["Pikachu","Squirtle","Charmander"])
table.add_column("Type",["Electric","Water","Fire"])
table.align="l"
print(table)
# table = PrettyTable()


# timmy = Turtle()
# timmy.shape("turtle")
# print(turtle.position)
# timmy.color('red','green')
# timmy.forward(100)
# timmy.right(90)
# timmy.forward(100)
# timmy.right(90)
# timmy.forward(100)
# timmy.right(90)
# timmy.forward(100)
#
#
# my_screen=Screen()
# my_screen.exitonclick()