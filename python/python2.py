#Gabriel Arias, 9/15/25, Turtle Program
import turtle
import keyboard
print("hello world")
def close_window():
    turtle.bye()
tn = turtle.Screen()
t = turtle.Turtle()
t.speed(8)
tn.bgcolor("black")
t.color("blue")
def circle(x,y):
    tn.tracer(0)
    t.goto(x,y)
    tn.tracer(1)
tn.onclick(circle)
def red2():
    t.color("red")
def green2():
    t.color("green")
def blue2():
    t.color("blue")
def orange2():
    t.color("orange")
def purple2():
    t.color("purple")
tn.onkey(close_window,"space")
tn.onkey(red2, "1")
tn.onkey(blue2, "2")
tn.onkey(green2, "3")
tn.onkey(orange2, "4")
tn.onkey(purple2, "5")
tn.listen()
turtle.mainloop()
turtle.done() 


