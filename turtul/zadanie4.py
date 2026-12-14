import turtle


def trojkat(kolor, dlugosc=120):
    turtle.fillcolor(kolor)
    turtle.begin_fill()
    for _ in range(3):
        turtle.forward(dlugosc)
        turtle.left(120)
    turtle.end_fill()


def rysuj_figure():
    turtle.speed(0)
    turtle.hideturtle()
    turtle.bgcolor("white")
    turtle.pensize(2)

    for i in range(6):
        turtle.penup()
        turtle.goto(0, 0)
        turtle.setheading(i * 60)
        turtle.pendown()
        if i % 2 == 0:
            trojkat("red")
        else:
            trojkat("blue")

    turtle.done()


if __name__ == "__main__":
    rysuj_figure()
