import turtle
pen=turtle.Turtle()
paper=turtle.Screen()

for i in range(4):
    pen.forward(100)
    pen.left(90)

for i in range(4):
    pen.backward(100)
    pen.left(90)
turtle.done()
