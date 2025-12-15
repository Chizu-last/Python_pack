"""
File: ord_of_characters.py
Programma che riceve in input una stringa di testo e stampa il codice di ciascun carattere
"""
__author__ = "maurizio.boscaini@gmail.com"
__version__ = "0.1 2025-11-26"

text = "Ciao"  # input("Testo: ")

for char in text:
    print(char, ord(char))