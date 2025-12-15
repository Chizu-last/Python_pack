"""Disegna 4 linee colorate in verticale
@author maurizio.boscaini@gmail.com
@version 1.0 2020-11-27
"""

import turtle

distanza = 20  # eval(input("Distanza: "))
lunghezza = 100  # eval(input("Lunghezza: "))
dim = 5  # eval(input("Dimensione penna: "))

turtle.pensize(dim)  # Penna di dimensione dim
turtle.shape("turtle")  # Costume di una "vera tartaruga"

# 1^ linea
turtle.pendown()
turtle.pencolor("red")  # Colore della penna "red"
turtle.forward(lunghezza)
turtle.penup()
turtle.backward(lunghezza)
turtle.left(90)
turtle.forward(distanza)
turtle.right(90)

# 2^ linea
turtle.pendown()
turtle.pencolor("green")  # Colore della penna "green"
turtle.forward(lunghezza)
turtle.penup()
turtle.backward(lunghezza)
turtle.left(90)
turtle.forward(distanza)
turtle.right(90)

# 3^ linea
turtle.pendown()
turtle.pencolor("blue")  # Colore della penna "blue"
turtle.forward(lunghezza)
turtle.penup()
turtle.backward(lunghezza)
turtle.left(90)
turtle.forward(distanza)
turtle.right(90)

turtle.pencolor("black")  # Colore della penna nero (così si vede sul violetto)
