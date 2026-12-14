import turtle

t = turtle.Turtle()
t.pensize(2)
t.speed(100)

def twarz():
    t.pendown()
    t.color('orange')
    t.begin_fill()
    t.circle(90)
    t.end_fill()
    
    t.color('red')
    t.circle(90, 637)
    t.penup()


def usmiech():
    t.pendown()
    t.color('red')
    t.right(90)
    t.circle(60, 180)
    t.setheading(0)
    t.penup()


def oko():
    t.pendown()
    t.color('lightblue')
    t.begin_fill()
    t.circle(20)
    t.end_fill()
    t.color('black')
    t.circle(20, 540)
    
    t.begin_fill()
    t.circle(10)
    t.end_fill()
    t.penup()
    

def nos():
    t.pendown()
    t.color('black')
    t.setheading(255)
    t.forward(50)
    t.left(90)
    t.forward(25)
    t.penup()


twarz()
t.setheading(0)
t.forward(30)
usmiech()
t.goto(-45, 120)
t.forward(45)
nos()
t.goto(-40, 90)
t.setheading(0)
oko()
t.back(80)
t.setheading(0)
t.right(90)
t.forward(40)
t.left(90)
oko()

t.hideturtle()
turtle.exitonclick()