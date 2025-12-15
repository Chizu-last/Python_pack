"""
Controlla se un anno è bisestile oppure no.
"""
__author__ = "maurizio.boscaini@marconiverona.edu.it"
__version__ = "2025-11-12"

# Input
year = int(input("Anno? "))

# Elaborazione
# Controllo se l'anno è bisestile
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    is_leap_year = True # Es. 1996, 2000
else:
    # year non è divisibile per 4 e non è un quadricentenario
    is_leap_year = False # Es. 2002, 2001, 1800

# Output
if is_leap_year == True:
    print(year, "è bisestile")
else:
    print(year, "non è bisestile")
