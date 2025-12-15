"""
File: turtle_square4.py
Draws a square.
"""
__author__ = "maurizio.boscaini@gmail.com"
__version__ = "0.1 2025-11-27"

from turtle import pensize, color, fd, left

pensize(10)
color("red")

for _ in range(4):
    fd(100)
    left(90)
