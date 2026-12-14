import turtle
import random
t = turtle.Turtle()
turtle.bgcolor('black')
t.speed(10000000000000)

kolory = ["white", "red", "blue", "green", "yellow"]

for x in range(40):
    t.color(random.choice(kolory))
    t.circle(30)
    t.forward(0)
    t.right(10)

t.penup()
t.setheading(0)
t.forward(115)
t.pendown()
t.right(90)

for x in range(150):
    t.color(random.choice(kolory))
    t.circle(30)
    t.forward(5)
    t.right(2.5)

t.penup()
t.goto(0, 0)
t.setheading(0)
t.forward(200)
t.pendown()
t.right(90)

for x in range(130):
    t.color(random.choice(kolory))
    t.circle(30)
    t.forward(10)
    t.right(2.8)


t.penup()
t.goto(0, 0)
t.setheading(0)
t.forward(280)
t.pendown()
t.right(90)

for x in range(360):
    t.color(random.choice(kolory))
    t.circle(30)
    t.forward(5)
    t.right(1)

t.hideturtle()
turtle.exitonclick()
