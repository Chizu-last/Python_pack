"""
Controlla se un anno è bisestile oppure no.
"""
__author__ = "maurizio.boscaini@marconiverona.edu.it"
__version__ = "2025-11-12"

# Input
year = int(input("Anno? "))

# Elaborazione
# Controllo se l'anno è bisestile
if year % 4 == 0:
    # year è divisibile per 4
    if year % 100 == 0:
        # year è un centenario
        if year % 400 == 0:
            # year è un quadricentenario
            is_leap_year = True  # Es. 2000
        else:
            # year non è un quadricentenario
            is_leap_year = False # Es. 1900
    else:
        # year non è un centenario
        is_leap_year = True # Es. 1996
else:
    # year non è divisibile per 4
    is_leap_year = False # Es. 2002, 2001

# Output
if is_leap_year == True:
    print(year, "è bisestile")
else:
    print(year, "non è bisestile")
