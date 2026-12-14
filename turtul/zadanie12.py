import turtle
import random
screen = turtle.Screen()
screen.title("Kliknij kulę, aby zniknęła")

colors = ["red", "green", "yellow", "purple", "orange"]
balls = []


def create_balls():
    for i in range(5):
        x = random.randint(-200, 200)
        y = random.randint(-200, 200)
        
        ball = turtle.Turtle()
        ball.shape("circle")
        ball.shapesize(5)
        ball.color(colors[i])
        ball.penup()
        ball.goto(x, y)
        balls.append(ball)


def klikniecie(x, y):
    for ball in balls:
        if ball.distance(x, y) < 50 and ball.fillcolor() != 'black':
            ball.color('black')
            break
    
    czarne = 0
    for ball in balls:
        if ball.fillcolor() == 'black':
            czarne += 1
    
    if czarne == len(balls):
        create_balls()


screen.onclick(klikniecie)
create_balls()
screen.mainloop()
