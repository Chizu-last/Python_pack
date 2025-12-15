n = int(input("n? "))
result = 0
i = 1

while i <= n:
    result = result + i
    i = i + 1
    
print("La somma dei numeri da 1 a", n, "è", result)