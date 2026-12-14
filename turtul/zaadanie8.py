import turtle
import random

window = turtle.Screen()
t = turtle.Turtle()
t.pensize(5)

kolory = ['red', 'blue', 'yellow', 'green', 'purple', 'orange']
licznik = 0


def kwadrat():
    for i in range(4):
        t.forward(20)
        t.right(90)


def okrag():
    t.circle(40)


def kolo():
    t.begin_fill()
    t.circle(40)
    t.end_fill()
    

def bye(): 
    turtle.bye() 


def click(x, y):
    t.color(random.choice(kolory))
    t.goto(x, y)


def rysuj():
    global licznik
    licznik += 1
    if licznik > 9:
        licznik = 1

    if 1 <= licznik <= 3:
        okrag()
    elif 4 <= licznik <= 6:
        kwadrat()
    else:
        kolo()


window.onclick(click)
window.onkey(rysuj, 'c')
window.onkey(bye, 'q')

window.listen()
window.mainloop()
