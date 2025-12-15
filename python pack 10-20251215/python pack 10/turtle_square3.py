"""
File: turtle_square3.py
Draws a square.
"""
__author__ = "maurizio.boscaini@gmail.com"
__version__ = "0.1 2025-11-27"

import turtle as t

t.pensize(10)
t.color("green")

for _ in range(4):
    t.fd(100)
    t.left(90)
