# This is code written for Chapter 2, Activity 14

# (Geometry: area of a triangle) Write a
# program that prompts the user to enter the
# three points (x1, y1), (x2, y2), and (x3, y3)
# of a triangle and displays its area.

import math

x1 = eval(input("Enter x1: "))
y1 = eval(input("Enter y1: "))

x2 = eval(input("Enter x2: "))
y2 = eval(input("Enter y2: "))

x3 = eval(input("Enter x3: "))
y3 = eval(input("Enter y3: "))

side1 = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
side2 = math.sqrt((x3 - x2)**2 + (y3 - y2)**2)
side3 = math.sqrt((x1 - x3)**2 + (y1 - y3)**2)

s = (side1 + side2 + side3) / 2
area = round(math.sqrt(s * (s - side1) * (s - side2) * (s - side3)), 2)

round(area)
print(f"The area of this triangle is {area}.")