# This is code written for Chapter 3, Activity 14

import turtle

radius = eval(input("Enter the radius: "))
x, y = 0,0

turtle.goto(x, y)

# black circle
turtle.color("black")
turtle.circle(radius)
turtle.penup()

# blue circle
turtle.color("blue")
turtle.goto(-2 * radius, 0)
turtle.pendown()
turtle.color("blue")
turtle.circle(radius)
turtle.penup()

# red circle
turtle.penup()
turtle.goto(2 * radius, 0)
turtle.pendown()
turtle.color("red")
turtle.circle(radius)
turtle.penup()

# yellow circle
turtle.goto(-radius,-radius)
turtle.pendown()
turtle.color("yellow")
turtle.circle(radius)
turtle.penup()

# green circle
turtle.goto(radius, -radius)
turtle.pendown()
turtle.color("green")
turtle.circle(radius)
turtle.penup()

turtle.done()