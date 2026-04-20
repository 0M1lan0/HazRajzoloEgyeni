import turtle

turtle.speed(0)
turtle.color("purple")
turtle.width(5)

hossz = 100
szog = 90

i = 0

while i < 4:
    turtle.forward(hossz)
    turtle.right(szog)

    i += 1

turtle.left(45)
turtle.forward(hossz / 1.41)
turtle.right(szog)
turtle.forward(hossz / 1.41)

turtle.done()