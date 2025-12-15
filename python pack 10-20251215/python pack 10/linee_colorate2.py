"""Disegna 4 linee colorate in verticale
@author maurizio.boscaini@gmail.com
@version 1.0 2020-11-27
"""
import turtle

distanza = 20 # eval(input("Distanza: "))
lunghezza = 100 # eval(input("Lunghezza: "))
dim = 5 # eval(input("Dimensione penna: "))

ninja = turtle.Turtle()     # Crea una tartaruga
ninja.pensize(dim)          # Penna di dimensione 8
ninja.shape("turtle")       # Costume di una "vera tartaruga"

# 1^ linea
ninja.pendown()
ninja.pencolor("red")    # Colore della penna "red"
ninja.forward(lunghezza)
ninja.penup()
ninja.backward(lunghezza)
ninja.left(90)
ninja.forward(distanza)
ninja.right(90)

# 2^ linea
ninja.pendown()
ninja.pencolor("green")    # Colore della penna "green"
ninja.forward(lunghezza)
ninja.penup()
ninja.backward(lunghezza)
ninja.left(90)
ninja.forward(distanza)
ninja.right(90)

# 3^ linea
ninja.pendown()
ninja.pencolor("blue")    # Colore della penna "blue"
ninja.forward(lunghezza)
ninja.penup()
ninja.backward(lunghezza)
ninja.left(90)
ninja.forward(distanza)
ninja.right(90)

ninja.pencolor("black")    # Colore della penna nero (così si vede sul violetto)
