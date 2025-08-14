from turtle import Turtle, Screen
import time
 
display = Screen()
display.setup(width = 800, height = 600)
display.bgcolor("black")
display.title("Pong Game")
display.tracer(0)

# Xay duong lop thanh truot
class Thanh_Truot(Turtle):
    def __init__(self, pos):
        super().__init__()
        self.color("white")
        self.shape("square")
        self.shapesize(5, 1)
        self.penup()
        self.goto(pos)
    def go_up(self):
        pos_y = self.ycor() + 10
        self.goto(self.xcor(), pos_y)
    def go_down(self):
        pos_y = self.ycor() - 10
        self.goto(self.xcor(), pos_y)

# Xay dung lop qua bong
class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.shape("circle")
        self.penup()

    def move_ball(self):
        pos_x = self.xcor() + 10
        pos_y = self.ycor() + 10
        self.goto(pos_x, pos_y)

# Tao ra doi tuong thanh truot trai va phai
thanh_truot_trai = Thanh_Truot((-350, 0))
thanh_truot_phai = Thanh_Truot((350, 0))

# Tao ra doi tuong qua bong
ball = Ball()

 
display.listen()
display.onkey(key = "Up", fun = thanh_truot_phai.go_up)
display.onkey(key = "Down", fun = thanh_truot_phai.go_down)
display.onkey(key = "e", fun = thanh_truot_trai.go_up)
display.onkey(key = "d", fun = thanh_truot_trai.go_down)
 
start_game = True
while start_game:
    time.sleep(0.05)
    display.update()
    ball.move_ball()
 
display.exitonclick()