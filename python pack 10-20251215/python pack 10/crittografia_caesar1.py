"""
File: uppercase.py
Programma che riceve in input una stringa di testo e
stampa versione crittografata con cifrario di Cesare.
"""
__author__ = "maurizio.boscaini@gmail.com"
__version__ = "0.1 2025-11-26"

text = "XZ"  # "FINITO?"  # input("Testo: ")

# ILQLWR?

for char in text:
    code = ord(char)
    
    # if code >= 97 and code <= 122:
    if 65 <= code <= 90:  # se char appartiene [65, 90]
        new_code = code + 3
        
        if new_code <= ord('Z'):
            print(chr(new_code), end="")
        else:
            # print(chr(new_code - 26), end="")
            new_code = (new_code - ord('Z')) + ord('A') - 1
            print(chr(new_code), end="")
    else:
        print(char, end="")
        