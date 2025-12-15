"""
File: turtle_square5.py
Draws a square.
"""
__author__ = "maurizio.boscaini@gmail.com"
__version__ = "0.1 2025-11-27"

from turtle import *  # forward(100)

pensize(10)
color("red")
fillcolor("blue")
begin_fill()

for _ in range(4):
    fd(100)
    left(90)

end_fill()

up()
goto(200, 200)
down()
fillcolor("white")
pensize(20)

begin_fill()

for _ in range(3):
    fd(100)
    left(120)

end_fill()

