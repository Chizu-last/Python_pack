# Conversioni di temperature
# Chiede all'utente di inserire un valore di temperatura
# e una lettera che indica il tipo di scala utilizzata ("C", "F", "K")
# e la tipologia di conversione richiesta ("C", "F", "K")
# ed effettua l'operazione di conversione. Es. :
#    Se l'utente inserisce 37 poi "C" e infine "F"
#    il sistema stampa: 98,6
#
# @author maurizio.boscaini@gmail.com
# @version 0.1 2016-12-01

temperatura_in = int(input("Temperatura: "))
scala_in = input("Scala in input (c=Celsius, f=Fahrenheit, k=Kelvin): ")
scala_out = input("Scala in output (c=Celsius, f=Fahrenheit, k=Kelvin): ")

if scala_in == "C" or scala_in == "c":
    if scala_out == "F" or scala_out == "f":
        temperatura_out = temperatura_in * 1.8 + 32
    else:
        temperatura_out = temperatura_in + 273.15  # Kelvin
elif scala_in == "F" or scala_in == "f":
    if scala_out == "C" or scala_out == "c":
        temperatura_out = (temperatura_in - 32) / 1.8
    else:
        temperatura_out = (temperatura_in - 32) / 1.8 + 273.15  # Kelvin
else:
    if scala_out == "C" or scala_out == "c":
        temperatura_out = temperatura_in - 273.15
    else:
        temperatura_out = (temperatura_in - 273.15) * 1.8 + 32  # Fahrenheit
    
print("Temperatura: ", temperatura_out, " °", scala_out, sep="")


