def calcolo(n):
    tabellina = []
    for i in range(1, 11):
        risultato = n * i
        tabellina.append(risultato)
    return tabellina

n = int(input("Inserisci numero per la tabellina: "))
tab = calcolo(n)
for i in range(10):
    print(tab[i])