"""
File: turtle_square5.py
Draws a square.
"""
__author__ = "maurizio.boscaini@gmail.com"
__version__ = "0.1 2025-11-27"

import turtle # turtle.forward(100)
import turtle as t  # t.forward(100)
from turtle import pensize, color, forward, left  # forward(100)
from turtle import *  # forward(100)

pensize(10)
color("red")

for _ in range(4):
    fd(100)
    left(90)
