"""
File: uppercase.py
Programma che riceve in input una stringa di testo e
stampa la stringa in maiuscolo.
"""
__author__ = "maurizio.boscaini@gmail.com"
__version__ = "0.1 2025-11-26"

text = "Ciao zebra 123"  # input("Testo: ")

# print(text.upper())

for char in text:
    code = ord(char)
    # print(char, code)
    
    # if code >= 97 and code <= 122:
    if 97 <= code <= 122:
        print(chr(code - 32), end="")
    else:
        print(char, end="")
        