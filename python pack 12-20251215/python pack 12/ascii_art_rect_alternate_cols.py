"""
File: ascii_art_rect_alternate_cols.py
Disegna un rettangolo in ASCII art con caratteri alternati per le colonne.
"""
__author__ = "maurizio.boscaini@marconiverona.edu.it"
__version__ = "0.1 2025-12-09"

def print_ascii_art_rect(num_rows: int, num_cols: int, char1: str, char2: str):
    """Disegna un rettangolo in ASCII art con caratteri alternati per le colonne.
    >>> print_ascii_art_rect(2, 4, "*", "#")
    *#*#
    *#*#
    >>> print_ascii_art_rect(3, 5, "*", "*")
    *****
    *****
    *****
    """
    for i in range(num_rows):
        for j in range(num_cols):
            # Modalità 1
            char = char1 if j % 2 == 0 else char2
            
            # Modalità 2
            if j % 2 == 0:
                char = char1
            else:
                char = char2
            
            print(char, end="")
            
        print()

import doctest
doctest.testmod(verbose=True)
