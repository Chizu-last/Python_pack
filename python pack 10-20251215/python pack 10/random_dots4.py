"""
File: random_dots2.py
Draws random dots onto the canvas.
"""
__author__ = "maurizio.boscaini@gmail.com"
__version__ = "0.1 2025-11-27"

from random import randint
from turtle import *  # forward(100)

n = 200
up()
speed(0)
colormode(255)

for _ in range(n):
    x = randint(-400, 400)
    y = randint(-400, 400)
    
    if x >= 0:
        r = randint(230, 255)
    else:
        r = randint(0, 50)
    
    g = randint(0, 255)
    b = randint(0, 255)
    radius = randint(5, 60)
    goto(x, y)
    color(r, g, b)
    dot(radius)
    
exitonclick()