import turtle
import random
t = turtle.Turtle()
screen = turtle.Screen()
t.shape('turtle')
t.pensize(2)
t.speed(100)

kolory = ['red', 'yellow', 'cyan', 'blue', 'orange', 'black', 'purple', 'pink', 'green']


def kwadrat(bok):
    t.pendown()
    t.color(random.choice(kolory))
    for j in range(4):
        t.forward(bok)
        t.right(90)
    t.penup()

dlugosc_boku = int(screen.numinput("Długość boku pierwszego", "Podaj długość:"))
przyrost = int(screen.numinput("Długość przyrost długości", "Podaj przyrost:"))
liczba_kwadratow = int(screen.numinput("Podaj liczbę kwadratów", "Podaj liczbę kwadratów:"))


# dlugosc_boku = 20
# przyrost = 10
# liczba_kwadratow = 20

x = 0
y = 0

for i in range(liczba_kwadratow):
    t.penup()
    t.goto(x, y)
    t.setheading(0)

    kwadrat(dlugosc_boku)

    dlugosc_boku += przyrost
    x += 10
    y += 5

t.hideturtle()
turtle.exitonclick()
