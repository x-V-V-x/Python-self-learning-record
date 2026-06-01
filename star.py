import turtle
size = 100
h = size * 0.866
def drawtriangle(size):
    for i in range(3):
        turtle.forward(size)
        turtle.left(120)
def star(x,y,angle,size):
    turtle.penup()
    turtle.goto(x,y)
    turtle.seth(angle)
    turtle.pendown()
    drawtriangle(size)
pos = [(0, 0, 0),(size,2*h/3,180)]
for x, y, angle in pos:
    star(x,y,angle,size)
turtle.done()
        