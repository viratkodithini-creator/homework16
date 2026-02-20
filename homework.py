import turtle
import random
import math

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("ULTRA NERD SQUARE")

turtle.colormode(255)

pen = turtle.Turtle()
pen.speed(0)
pen.color(0, 255, 0)  # hacker green
pen.pensize(2)
pen.hideturtle()

size = 200

# Draw axes
pen.penup()
pen.goto(-300, 0)
pen.pendown()
pen.goto(300, 0)

pen.penup()
pen.goto(0, -300)
pen.pendown()
pen.goto(0, 300)

# Tick marks
for i in range(-200, 201, 50):
    pen.penup()
    pen.goto(i, -5)
    pen.pendown()
    pen.goto(i, 5)
    pen.penup()
    pen.goto(-5, i)
    pen.pendown()
    pen.goto(5, i)

# Draw main square centered at origin
pen.penup()
pen.goto(-size/2, size/2)
pen.setheading(0)
pen.pendown()

for _ in range(4):
    pen.forward(size)
    pen.right(90)

# Label the square
pen.penup()
pen.goto(-90, size/2 + 20)
pen.write("S = a^2", font=("Courier", 14, "bold"))

pen.goto(-120, -size/2 - 40)
pen.write("Area = {}^2 = {}".format(size, size**2),
          font=("Courier", 12, "normal"))

# Add nerd constants
constants = [
    "pi ≈ {:.5f}".format(math.pi),
    "e ≈ {:.5f}".format(math.e),
    "√2 ≈ {:.5f}".format(math.sqrt(2))
]

y_pos = 250
for c in constants:
    pen.goto(-290, y_pos)
    pen.write(c, font=("Courier", 10, "normal"))
    y_pos -= 20

# Binary rain inside square
for _ in range(80):
    x = random.randint(int(-size/2)+10, int(size/2)-10)
    y = random.randint(int(-size/2)+10, int(size/2)-10)
    pen.goto(x, y)
    pen.write(random.choice(["0", "1"]),
              align="center",
              font=("Courier", 10, "normal"))

turtle.done()