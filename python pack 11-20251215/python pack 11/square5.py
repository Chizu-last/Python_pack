""" Stampa un quadrato in ASCII art di lato 5 con il carattere "?" """


def print_square5():  # Definizione della funzione
    for i in range(5):
        for j in range(5):
            print("?", end="")
        print()


print_square5()  # Invocazione della funzione
print()
print_square5()  # Invocazione della funzione