import turtle
import random
screen = turtle.Screen()
t = turtle.Turtle()
t.speed(100)

kolory_kul = ['orange', 'blue', 'green', 'yellow', 'purple']
kolory = ['orange', 'blue', 'green', 'yellow', 'purple', 'brown', 'pink', 'black', 'lightblue', 'lightgreen', 'wheat']


def kolo(kolor):
    t.pendown()
    t.color(kolor)
    t.begin_fill()
    t.circle(25)
    t.end_fill()
    t.penup()


t.penup()
t.back(200)
for i in range(5):
    kolo(kolory_kul[i])
    t.forward(100)

t.goto(0, 0)
t.right(90)
t.forward(150)
wylosowanyKolor = random.choice(kolory)
kolo(wylosowanyKolor)
t.forward(150)
t.right(90)
t.forward(250)
czyJest = False

for i in range(5):
    if wylosowanyKolor == kolory_kul[i]:
        czyJest = True

if czyJest:
    t.color('green')
    t.write(f"Wygrałeś! Wylosowana kula ma kolor {wylosowanyKolor}", font=("Comic Sanserif", 20, ""))
else:
    t.color('red')
    t.write(f"Spróbuj jeszcze raz. Wylosowana kula ma kolor {wylosowanyKolor}", font=("Comic Sanserif", 20, ""))

t.hideturtle()
turtle.exitonclick()
