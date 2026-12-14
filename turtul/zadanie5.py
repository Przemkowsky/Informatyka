import turtle
t = turtle.Turtle()
t.shape('turtle')
t.pensize(3)
t.speed(100)


def trojkat(rozmiar, kolor):
    t.color(kolor)
    t.begin_fill()

    for j in range(3):
        t.right(120)
        t.forward(rozmiar)

    t.end_fill()
    t.color("black")

    for j in range(3):
        t.right(120)
        t.forward(rozmiar)


t.right(90)
t.forward(75)
t.left(90)

t.color("green")
t.begin_fill()
t.circle(130)
t.end_fill()
t.color("black")
t.circle(130)
t.penup()
t.left(90)
t.forward(30)
t.right(90)
t.pendown()
t.color("yellow")
t.begin_fill()
t.circle(100)
t.end_fill()
t.color("black")
t.circle(100)
t.penup()

t.left(90)
t.forward(100)
t.right(90)
t.pendown()

t.right(90)
for i in range(3):
    trojkat(100, "red")
    t.left(60)
    trojkat(100, "blue")
    t.left(60)

t.hideturtle()
turtle.exitonclick()
