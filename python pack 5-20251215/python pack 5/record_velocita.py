"""Crea un programma Python, opportunamente commentato
che si comporti nel seguente modo:
stampa in output la velocità in km all'ora del record del mondo dei 100 metri piani,
calcolata a partire da tempo e distanza.
"""
__author__ = "maurizio.boscaini@marconiverona.edu.it"
__version__ = "1.0 2024-10-30"

# Input/Dati iniziali
seconds = 9.58

# Processing (elaborazione)
seconds_per_km = (seconds / 100) * 1000
seconds_per_hour = 60 * 60  # 60 minuti * 60 secondi = secondi in un ora
meters_per_hour = (1000 * seconds_per_hour) / seconds_per_km
# meters_per_hour : meters_per_km = seconds_per_hour : seconds_per_km

kmh = meters_per_hour / 1000

# Output
print("km/h", kmh)


