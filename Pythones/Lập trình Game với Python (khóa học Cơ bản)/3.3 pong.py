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
        self.distance_move_x = 10
        self.distance_move_y = 10


    def move_ball(self):
        pos_x = self.xcor() + self.distance_move_x
        pos_y = self.ycor() + self.distance_move_y
        self.goto(pos_x, pos_y)

    def ball_touch_wwall(self):
        self.distance_move_y *= -1
    
    def ball_touch_thanhTruot(self):
        self.distance_move_x *= -1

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
    time.sleep(0.2)
    display.update()
    ball.move_ball()
    print(ball.distance(thanh_truot_trai))
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.ball_touch_wwall()

    if ball.distance(thanh_truot_phai) < 30:
        ball.ball_touch_thanhTruot()
    
    if ball.distance(thanh_truot_trai) < 30:
        ball.ball_touch_thanhTruot()

display.exitonclick()