# This is code written for Chapter 2, Activity 26

# (Turtle: draw a circle) Write a program that
# prompts the user to enter the center and
# radius of a circle, and then displays the
# circle and its area, as shown in Figure 2.5

import math
import turtle

x = eval(input("Enter x coordinate of center: "))
y = eval(input("Enter y coordinate of center: "))

radius = eval(input("Enter the radius of circle: "))

turtle.penup()
turtle.goto(x,y - radius)
turtle.pendown()
turtle.circle(radius)

turtle.penup()
turtle.hideturtle()
area = math.pi * radius ** 2
turtle.goto(x,y)
turtle.write(f"{area:.2f}")

turtle.done()






