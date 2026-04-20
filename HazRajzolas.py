import turtle

turtle.speed(0)
turtle.color("purple")
turtle.width(3)

hossz = 100
szog = 90

i = 0

while i < 4:
    turtle.forward(hossz)
    turtle.right(szog)

    i += 1

turtle.done()