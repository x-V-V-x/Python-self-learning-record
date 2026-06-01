import turtle
size = 100
turtle.speed(1)
def triangle(size):
    for _ in range(3):
        turtle.fd(size)
        turtle.seth(turtle.heading()+120)
def draw_at(x,y,angle,size):
    #turtle.penup()
    turtle.goto(x,y)
    turtle.seth(angle)
    turtle.pendown()
    triangle(size)
h = size*0.866
positions = [(0,0,0),(size,0,0),(size/2,h,0),(size/2,h,300)]
for x,y,angle in positions:
    draw_at(x,y,angle,size)
turtle.done()
