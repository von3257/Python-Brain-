# This is code written for Chapter 6, Activity 47

# (Turtle: two chessboards) Write a program that displays two chessboards, as
# shown in Figure 6.13. Your program should define at least the following function:
# # Draw one chessboard whose upper-left corner is at
# # (startx, starty) and bottom-right corner is at (endx, endy)
# def drawChessboard(startx, endx, starty, endy):

import turtle

def chessboard(startx, endx, starty, endy):
    turtle.penup()
    turtle.goto(startx,starty)
    square = (endx - startx) / 8
    rows = 8
    columns = 8

    for row in range(rows):
        for col in range(columns):
            if (row + col) % 2 == 0:
                turtle.fillcolor("white")
            else:
                turtle.fillcolor("black")
            turtle.pendown()
            turtle.begin_fill()
            for _ in range(4):
                turtle.forward(square)
                turtle.right(90)

            turtle.end_fill()
            turtle.penup()
            turtle.forward(square)
        turtle.goto(startx, starty - square * (row + 1))

    turtle.goto(startx, starty)
    turtle.color("black")
    turtle.pendown()
    for _ in range(4):
        turtle.forward(square * 8)
        turtle.right(90)
    turtle.penup()

chessboard(-160, 160, 160, -160)
chessboard(200, 520, 160, -160)

turtle.done()
