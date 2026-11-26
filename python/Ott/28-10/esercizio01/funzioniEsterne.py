def prendiValori(valore_prefissato):
    n_merci = int(input("Numero di merci: "))
    merci = []
    cont = 0
    for i in range(n_merci):
        while True:
            try:
                merci.append(float(input(f"Inserisci il prezzo del prodotto numero {i + 1}: ")))
                if merci[i] > valore_prefissato:
                    cont += 1
                break
            except ValueError:
                print("Reinserisci, ValueError. Solo Float")
    return merci, cont