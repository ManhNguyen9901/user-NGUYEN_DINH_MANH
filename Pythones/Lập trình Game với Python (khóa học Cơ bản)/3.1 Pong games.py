from turtle import Turtle, Screen

display = Screen()
display.setup(width = 800, height = 600)
display.bgcolor("black")
display.title("Pong Game")
display.tracer(0)

thanh_truot = Turtle()
thanh_truot.color("white")
thanh_truot.shape("square")
thanh_truot.shapesize(5, 1)
thanh_truot.penup()
thanh_truot.goto(350, 0)

def go_up():
    pos_y = thanh_truot.ycor() + 10
    thanh_truot.goto(thanh_truot.xcor(), pos_y)

def go_down():
    pos_y = thanh_truot.ycor() - 10
    thanh_truot.goto(thanh_truot.xcor(), pos_y)

display.listen()
display.onkey(key = "Up", fun = go_up)
display.onkey(key = "Down", fun = go_down)

start_game = True
while start_game:
    display.update()

display.exitonclick()
