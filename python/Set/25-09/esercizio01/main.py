import math
numero = float(input("Sparami un numero per radice quadrata: "))
try:
    print(f"{math.sqrt(numero)}")

except ValueError:
    print("Errore")

finally:
    print("Programma terminato")