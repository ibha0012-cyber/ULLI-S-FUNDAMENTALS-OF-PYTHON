import turtle
pen=turtle.Turtle()
paper=turtle.Screen()

paper.bgcolor('skyblue')
pen.up()
pen.goto(-300,-200)
pen.down()
for i in range(3):
    pen.forward(300)
    pen.left(120)

pen.up()
pen.goto(300,300)
pen.down()
turtle.done()