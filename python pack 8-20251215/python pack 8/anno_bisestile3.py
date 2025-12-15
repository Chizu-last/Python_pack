"""
Controlla se un anno è bisestile oppure no.
"""
__author__ = "maurizio.boscaini@marconiverona.edu.it"
__version__ = "2025-11-12"

# Input
year = int(input("Anno? "))

# Elaborazione
# Controllo se l'anno è bisestile
is_leap_year = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0

# Output
if is_leap_year:
    print(year, "è bisestile")
else:
    print(year, "non è bisestile")
