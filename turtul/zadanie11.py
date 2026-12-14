import turtle
import time
import random

turtle.bgcolor('grey')
turtle.title("Wyścig żółwi")

meta = turtle.Turtle()
meta.color('white')
meta.penup()
meta.goto(280, 280)
meta.write("Meta", font=("Arial", 15, "bold"))
meta.penup()
y = 240
meta.goto(300, y)
meta.pendown()
while meta.position()[1] >= - 300:
    meta.color('black')
    y -= 20
    meta.goto(300, y)
    meta.color('white')
    y -= 20
    meta.goto(300, y)
meta.hideturtle()

red = turtle.Turtle()
cyan = turtle.Turtle()
purple = turtle.Turtle()
blue = turtle.Turtle()
green = turtle.Turtle()
black = turtle.Turtle()

zolwie = [cyan, red, purple, blue, green, black]
colors = ['cyan', 'red', 'purple', 'blue', 'green', 'black']
kolory = ['cyjan', 'czerwony', 'fioletowy', 'niebieski', 'zielony', 'czarny']
i = 0
j = 200

for zolw in zolwie:
    zolw.shape('turtle')
    zolw.color(colors[i])
    i += 1
    zolw.pensize(7)
    zolw.penup()
    zolw.goto(-200, j)
    j -= 100
    zolw.pendown()

monety = 10
pom = turtle.Turtle()
pom.penup()
pom.color('black')
pom.goto(-150, 320)
pom.pendown()
pom.write("Obstaw, który żółw wygra: ", font=("Arial", 20, "bold"))
pom.penup()
p = -300
pom.goto(p, 280)
for k in range(6):
    pom.color(colors[k])
    pom.pendown()
    pom.write(f"{k+1} - {kolory[k]}", font=("Arial", 12, ""))
    pom.penup()
    p += 100
    pom.goto(p, 280)
pom.hideturtle()

pom2 = turtle.Turtle()
pom2.hideturtle()

while monety > 0:
    pom2.clear()
    pom2.penup()
    pom2.goto(-400, 320)
    pom2.pendown()
    pom2.write(f"Monet masz: {monety}", font=("Arial", 18, ""))
    pom2.penup()

    while True:
        typ = int(input("Podaj swój typ: "))
        typ -= 1
        stawka = int(input("Podaj o ile chcesz się założyć: "))
        if 0 <= typ < 5 and 0 < stawka <= monety:
            monety -= stawka
            break
        else:
            print("Złe wartości")

    for zolw in zolwie:
        zolw.clear()
        
    j = 200
    for zolw in zolwie:
        zolw.penup()
        zolw.goto(-200, j)
        zolw.pendown()
        j -= 100

    odliczanie = turtle.Turtle()
    odliczanie.color('white')
    odliczanie.penup()
    odliczanie.goto(-200, 200)
    odliczanie.hideturtle()
    for x in range(3):
        odliczanie.write(3-x, font=("Arial", 40, 'bold'))
        time.sleep(1)
        odliczanie.clear()
    odliczanie.write("Start !!!", font=("Arial", 30, 'bold'))

    def sprawdz():
        global wygrany
        nr = 0
        for zawodnik in zolwie:
            if zawodnik.position()[0] >= 300:
                wygrany = zawodnik
                kolor = zawodnik.pencolor()
                odliczanie.clear()
                odliczanie.color(kolor)
                odliczanie.write(f'Wygrał {kolory[nr].upper()} !!', font=("Arial", 20, 'bold'))
                return True
            nr += 1
        return False

    wygrany = None
    first = random.choice(zolwie)
    while True:
        for zolw in zolwie:
            zolw.forward(random.randint(0, 70))
            if sprawdz():
                break
        else:
            continue
        time.sleep(0.3)
        break
    time.sleep(1.5)
    odliczanie.clear()

    if wygrany == zolwie[typ]:
        monety += stawka * 2
        print(f"Gratulacje! Masz teraz {monety} monet.")
    else:
        print("Przegrałeś! Zostało ci monet:", monety)
