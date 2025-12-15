"""Calcolo della velocità in km/h e m/s"""
# Dati iniziali
secondi = int(input("Secondi? "))
metri = int(input("Metri? "))

# Velocità in m/s
m_s = metri / secondi
km = metri / 1000

# Velocità in km/h, uso la seguente proporzione:
# km : km_h = secondi_totali : 3600
km_h = km * 3600 / secondi

# Output
print("Velocità:", round(m_s, 2), "m/s")
print("Velocità:", round(km_h, 2), "km/h")
                                      

