import turtle
def drawCircle(count=9,step=20):
    turtle.speed(0)
    for i in range(count,0,-1):
        radius = i * step
        turtle.penup()
        turtle.goto(0,-radius)
        turtle.pendown()
        if i % 2 == 0:
            turtle.fillcolor("white")
        else:
            turtle.fillcolor("red")
        turtle.begin_fill()
        turtle.circle(radius)
        turtle.end_fill()

    turtle.penup()
    turtle.goto(0,-5)
    turtle.pendown()
    turtle.fillcolor("black")
    turtle.circle(5)
    turtle.end_fill()

turtle.bgcolor("lightyellow")
drawCircle()
turtle.done()
