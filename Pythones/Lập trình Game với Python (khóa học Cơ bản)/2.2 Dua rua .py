from turtle import Turtle, Screen
from random import randint

start_race = False
display = Screen()
display.setup(600, 400)
# Hien thi ra hop thoai chon chu rua may man
user_choice = display.textinput(title = "Moi ban chon chu rua may man", prompt = "Ban se chon chu rua co mau gi? ")


turtle_colors = ["red", "orange", "yellow", "green", "blue", "purple"]

if user_choice:
    start_race = True

# Khai bao danh sach cac chu rua
turtle_list = []
distance = 0
for i in range(6):
    me = Turtle(shape = "turtle")
    me.color(turtle_colors[i])
    me.penup()
    distance += 50
    me.goto(x = -280, y = -160 + distance)
    turtle_list.append(me)
 
while start_race:
    for turtle_each in turtle_list:
        if turtle_each.xcor() > 260:
            start_race = False
            win_color = turtle_each.pencolor()
            if win_color == user_choice:
                print("Chuc mung ban, chu rua ma ban chon da chien thang")
            else:
                print(f"Ban da thua, chu rua co mau {win_color} da chien thang")

        step = randint(1, 10)
        turtle_each.forward(step)

display.exitonclick()
