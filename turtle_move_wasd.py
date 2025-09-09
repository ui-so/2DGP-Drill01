import turtle

def move_W():
    turtle.setheading(90)
    turtle.forward(50)
    turtle.stamp()

def move_A():
    turtle.setheading(180)
    turtle.forward(50)
    turtle.stamp()

def move_S():
    turtle.setheading(270)
    turtle.forward(50)
    turtle.stamp()

def move_D():
    turtle.setheading(0)
    turtle.forward(50)
    turtle.stamp()

def restart():
    turtle.reset()

turtle.shape('turtle')

turtle.onkey(move_W, 'w')
turtle.onkey(move_A, 'a')
turtle.onkey(move_S, 's')
turtle.onkey(move_D, 'd')
turtle.onkey(restart, 'Escape')
turtle.listen()
turtle.mainloop()
