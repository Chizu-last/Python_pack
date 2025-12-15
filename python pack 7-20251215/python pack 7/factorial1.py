n = int(input("n? "))
result = 1
i = 1

while i <= n:
    result = result * i
    i = i + 1
    
print("Il fattoriale di", n, "è", result)