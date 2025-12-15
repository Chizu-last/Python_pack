"""
File: myprint2.py
Stampa un messaggio con una riga prima e dopo
con un numero di asterischi pari alla sua lunghezza del messaggio.

myprint1("Hello World!")
************
Hello World!
************

myprint2("Hello World!")
****************
* Hello World! *
****************


"""
__author__ = "maurizio.boscaini@gmail.com"
__version__ = "0.1 2025-12-03"

def myprint1(message):
    n = len(message)
    print("*" * n)
    print(message)
    print("*" * n)
    
def myprint2(message):
    n = len(message) + 4
    print("*" * n)
    print("* " + message +" *")
    print("*" * n)

def myprint3(message):
    message = "* " + message +" *"
    n = len(message)
    print("*" * n)
    print(message)
    print("*" * n)
    
myprint1("Hello World!")
myprint2("Hello World!")
myprint3("Hello World!")