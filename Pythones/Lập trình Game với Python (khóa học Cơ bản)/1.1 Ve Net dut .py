import turtle
me = turtle.Turtle()
me.shape("turtle") # dat hinh dang con rua  
me.color("blue")
for _ in range(4):
    for _ in range(15):
        me.forward(15)
        me.penup()
        me.forward(15)
        me.pendown()
    me.right(90)        

display = turtle.Screen()
display.exitonclick()