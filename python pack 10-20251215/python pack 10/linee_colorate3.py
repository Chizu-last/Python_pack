"""Disegna 4 linee colorate in verticale
@author maurizio.boscaini@gmail.com
@version 1.0 2020-11-27
"""
from turtle import *

distanza = 20 # eval(input("Distanza: "))
lunghezza = 100 # eval(input("Lunghezza: "))
dim = 10 # eval(input("Dimensione penna: "))

pensize(dim)          # Penna di dimensione dim
shape("turtle")       # Costume di una "vera tartaruga"

# DRY = Don't Repeat Yourself
# Lazy

for color in ("rosso", "green", "blue", "fuchsia", "yellow"):
    pendown()
    pencolor(color)    # Colore della penna "red"
    forward(lunghezza)
    penup()
    backward(lunghezza)
    left(90)
    forward(distanza)
    right(90)

pencolor("black")    # Colore della penna nero (così si vede sul violetto)
