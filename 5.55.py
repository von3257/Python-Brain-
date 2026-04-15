#5.55
import turtle
turtle.penup()
turtle.goto (-160, 160)
square = 40
rows = 8
columns = 8
for row in range(rows):
    for col in range(columns):
        if (row + col) % 2 == 0:
            turtle.color("white")
        else:
            turtle.color("black")

        turtle.begin_fill()
        for _ in range(4):
            turtle.pendown()
            turtle.forward(square)
            turtle.right(90)
        turtle.penup()
        turtle.end_fill()
        turtle.forward(square)

    turtle.goto(-160, 160 - square * (row + 1))

turtle.goto(-160, 160)
turtle.color("black")
turtle.pendown()
turtle.pensize(3)
turtle.forward(40 * 8)
turtle.right(90)
turtle.forward(40 * 8)
turtle.right(90)
turtle.forward(40 * 8)
turtle.right(90)
turtle.forward(40 * 8)
turtle.right(90)
turtle.penup()

turtle.done()