"""
File: random_dots1.py
Draws a square.
"""
__author__ = "maurizio.boscaini@gmail.com"
__version__ = "0.1 2025-11-27"

from random import randint
from turtle import *  # forward(100)

n = 100
up()
speed(0)

for _ in range(n):
    x = randint(-400, 400)
    y = randint(-400, 400)
    goto(x, y)
    dot(20)
    