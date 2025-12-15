"""
Stampa un rettangolo in ASCII art
con il ciclo for.
*****
*****
*****

@author maurizio.boscaini@gmail.com
@version 0.1 2018-11-21
"""
b = int(input("Base: "))
h = int(input("Altezza: "))
char = input("Carattere: ")

# 1° modo
for i in range(h):  # Ripeti per h volte
    for j in range(b):  # Ripeti per b volte
        print(char, end="")
    print()

print()

# 2° modo
for _ in range(h):  # Ripeti per h volte
    print(char * b)











