"""Crea un programma Python, opportunamente commentato
che si comporti nel seguente modo:
stampa in output la velocità in km all'ora del record del mondo dei 100 metri piani,
calcolata a partire da tempo e distanza.
"""
__author__ = "maurizio.boscaini@marconiverona.edu.it"
__version__ = "1.0 2024-10-30"

# Input/Dati iniziali
t = 9.58
d = 100

# Processing (elaborazione)
speed_ms = d / t
# speed_ms : speed_hour = 1000 : 3600
speed_hour = speed_ms * 3600 / 1000

# Output
print("km/h", speed_hour)


