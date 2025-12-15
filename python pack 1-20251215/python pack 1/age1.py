"""Programma per vedere se una persona è maggiorenne o minorenne.
@author maurizio.boscaini@marconiverona.edu.it
@version 2025-10-02
"""
# a = "7"
# b = "4"
# print(a + b)
age = int(input("Età? "))

if age >= 18:
    print("adult")
else:
    print("minor")
    
if age != 45:
    print("Tu puoi!")
    
print("Fine")