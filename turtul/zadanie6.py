import turtle

screen = turtle.Screen()
screen.title("Domek")
screen.bgcolor("lightblue")

t = turtle.Turtle()
t.speed(300)
t.hideturtle()

def rysuj_prostokat(szerokosc, wysokosc, kolor_wypelnienia, kolor_obramowania=None):
    if kolor_obramowania:
        t.pencolor(kolor_obramowania)
        t.pensize(2)
    else:
        t.pencolor(kolor_wypelnienia)
    
    t.fillcolor(kolor_wypelnienia)
    t.begin_fill()
    for _ in range(2):
        t.forward(szerokosc)
        t.left(90)
        t.forward(wysokosc)
        t.left(90)
    t.end_fill()

t.penup()
t.goto(-75, -100)
t.pendown()
rysuj_prostokat(150, 150, "gray")

t.penup()
t.goto(-75, 50)
t.pendown()
t.pencolor("red")
t.fillcolor("red")
t.begin_fill()
t.goto(0, 180)
t.goto(75, 50)
t.goto(-75, 50)
t.end_fill()

t.penup()
t.goto(-20, -100)
t.pendown()
rysuj_prostokat(40, 70, "firebrick")

t.penup()
t.goto(-55, -10)
t.pendown()
rysuj_prostokat(30, 30, "yellow", "black")

t.penup()
t.goto(25, -10)
t.pendown()
rysuj_prostokat(30, 30, "yellow", "black")

turtle.done()