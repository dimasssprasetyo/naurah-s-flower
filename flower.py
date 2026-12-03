import turtle
import math

s = turtle.Screen()
s.title("naurah's flower")
s.setup(850, 700)
s.bgcolor("#14243A")

t = turtle.Turtle()
t.speed(2)
t.hideturtle()
t.pensize(2)

def draw_oval(cx, cy, angle_deg, length, width, fill, outfill):

    angle = math.radians(angle_deg)

    t.penup()
    t.pencolor(outfill)
    t.fillcolor(fill)

    t.begin_fill()

    for deg in range(0, 361, 10):

        theta = math.radians(deg)

        u = length * math.cos(theta)
        v = width * math.sin(theta)

        x = cx + u * math.cos(angle) - v * math.sin(angle)
        y = cy + u * math.sin(angle) + v * math.cos(angle)

        t.goto(x, y)

        if deg == 0:
            t.pendown()

    t.end_fill()
    t.penup()

def draw_flower(cx, cy, size):

    colors = [
        "#FFE66D",
        "#FFD84A",
        "#FFF09A",
        "#FFDB55",
        "#FFE88A"
    ]

    for i in range(5):
        angle = 90 + i * 72

        a = math.radians(angle)

        px = cx + 22 * size * math.cos(a)
        py = cy + 22 * size * math.sin(a)

        draw_oval(
            px, py, angle,
            43 * size,
            18 * size,
            colors[i],
            "#E8B83E"
        )

    t.goto(cx, cy)
    t.dot(int(22 * size), "#D88900")

    for i in range(8):

        angle = math.radians(i * 45)

        x = cx + 7 * size * math.cos(angle)
        y = cy + 7 * size * math.sin(angle)

        t.goto(x, y)
        t.dot(max(2, int(4 * size)), "#FFF2B0")

t.pencolor("#397D3B")
t.pensize(7)

t.penup()
t.goto(0, -250)
t.pendown()
t.goto(0, 55)

t.penup()
t.goto(0, 35)
t.pendown()
t.goto(-55, 105)

t.penup()
t.goto(0, 35)
t.pendown()
t.goto(55, 105)

draw_oval(
    -35, -100, 145,
    55, 17,
    "#4C9B50", "#286B35"
)

draw_oval(
    35, -160, 35,
    55, 17,
    "#4C9B50", "#286B35"
)

draw_flower(0, 65, 1.0)
draw_flower(-55, 115, 0.65)
draw_flower(55, 115, 0.65)

turtle.done()
