
# ==================================
# IMPORTS & WINDOWS DISPLAY SETTINGS
# ==================================

import ctypes

try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)
except:
    pass

import turtle
import math
import os
from PIL import Image, ImageGrab


# ==================================
# TURTLE SETUP
# ==================================

s = turtle.Screen()
s.title("naurah's flower")
s.setup(850, 700)
s.bgcolor("#14243A")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()
t.pensize(2)


# ==================================
# AUTOMATIC GIF RECORDING
# ==================================

frames = []
capture_count = 0
CAPTURE_EVERY = 4

canvas = s.getcanvas()._canvas
s.update()


def capture_frame():

    s.update()

    x = canvas.winfo_rootx()
    y = canvas.winfo_rooty()

    width = canvas.winfo_width()
    height = canvas.winfo_height()

    frame = ImageGrab.grab(
        bbox=(
            x,
            y,
            x + width,
            y + height
        )
    )

    frames.append(frame.convert("RGB"))


# Capture blank background
capture_frame()


# Save original goto function
original_goto = t.goto


def recorded_goto(x, y):

    global capture_count

    original_goto(x, y)
    s.update()

    capture_count += 1

    if capture_count % CAPTURE_EVERY == 0:
        capture_frame()


# Replace goto with recording version
t.goto = recorded_goto


# ==================================
# DRAW OVAL
# ==================================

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


# ==================================
# DRAW FLOWER
# ==================================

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


# ==================================
# DRAW STEM
# ==================================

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


# ==================================
# DRAW LEAVES
# ==================================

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


# ==================================
# DRAW FLOWERS
# ==================================

draw_flower(0, 65, 1.0)
draw_flower(-55, 115, 0.65)
draw_flower(55, 115, 0.65)


# ==================================
# SAVE GIF
# ==================================

s.update()
capture_frame()

gif_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "flower.gif"
)

frames[0].save(
    "flower.gif",
    save_all=True,
    append_images=frames[1:],
    duration=100,
    loop=1,
    disposal=2
)

print("GIF successfully created!")
print("Saved at:", gif_path)

turtle.done()
