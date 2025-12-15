"""
File: inc.py
Incrementa un numero.
"""
__author__ = "maurizio.boscaini@gmail.com"
__version__ = "0.1 2025-12-03"

def inc1(n):
    return n + 1

def inc(n, step):
    return n + step

x = print(inc1(5))
print(x)

print(inc(5, 1))