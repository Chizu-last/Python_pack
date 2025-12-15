"""
Calcolo della serie di Fibonacci
"""
n = 6
a, b = 1, 1
i = 2

while i <= n:
    a, b = b, a + b
    print(i, a)
    i = i + 1
    
print("Numero di coppie al mese", n, ":", a) 
