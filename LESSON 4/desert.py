import turtle
pen=turtle.Turtle()
paper=turtle.Screen()
pen.speed(100)
paper.bgcolor('skyblue')
pen.up()
pen.goto(-300,-200)
pen.down()


#pyramid()
pen.fillcolor('yellow')
pen.begin_fill()
for i in range(3):
    pen.forward(300)
    pen.left(120)
pen.end_fill()

pen.up()
pen.goto(280,280)
pen.down()

#sun
pen.fillcolor('yellow')
pen.begin_fill()
for i in range(4):
    pen.forward(100)
    pen.left(90)
pen.end_fill()


pen.right(45)
pen.up()
pen.goto(260,330)
pen.down()

#sun
pen.fillcolor('yellow')
pen.begin_fill()
for i in range(4):
    pen.forward(100)
    pen.left(90)
pen.end_fill()


pen.up()
pen.goto(-410,-450)
pen.down()
pen.left(45)


#land
pen.fillcolor("#197116")
pen.begin_fill()
for i in range(2):
    pen.forward(900)
    pen.left(90)
   
    pen.forward(250)
    pen.left(90)
pen.end_fill()


turtle.done()