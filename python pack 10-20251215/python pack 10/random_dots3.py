"""
File: random_dots3.py
Draws random dots onto the canvas.
"""
__author__ = "maurizio.boscaini@gmail.com"
__version__ = "0.1 2025-11-27"

from random import randint
from turtle import *  # forward(100)
import time

n = 2
up()
speed(0)
colormode(255)
shape("circle")

for _ in range(n):
    for _color in "red", "blue", "yellow", "black":
        x = randint(-400, 400)
        y = randint(-400, 400)
        goto(x, y)
        color(_color)
        shapesize(3, 3)
        stamp()
        time.sleep(0.1)
