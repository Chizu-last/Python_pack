"""
File: myprint.py
Incrementa un numero.
"""
__author__ = "maurizio.boscaini@gmail.com"
__version__ = "0.1 2025-12-03"

def myprint(message):
    print("*" * 20)
    print(message)
    print("*" * 20)
    # return None
    
def myprint2(message):
    message = "* " + message
    print("*" * 20)
    print(message)
    print("*" * 20)
    # return None

def myprint3(message):
    message = "* " + message
    print("*" * 20)
    print(message)
    print("*" * 20)
    return message
    
message = "Hello, Gianni!"
x = myprint(message)
myprint2(message)
message = myprint3(message)
print(message)
