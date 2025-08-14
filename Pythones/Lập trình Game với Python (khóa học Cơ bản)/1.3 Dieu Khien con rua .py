from turtle import Turtle, Screen

me = Turtle()
me.color("red")
me.shape("turtle")

def tien():
    me.forward(20)

def lui():
    me.backward(20)
def trai():
    me.left(20)
def phai():
    me.right(20)
display = Screen()
display.listen()
display.onkey(key="Up", fun=tien)
display.onkey(key="Down", fun=lui)
display.onkey(key="Left", fun=trai)
display.onkey(key="Right", fun=phai)

display.exitonclick()