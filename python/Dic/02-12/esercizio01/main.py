'''
Acquisire otto numeri interi in una tupla. Calcolare somma, media, minimo, massimo e numero
di valori pari.
Input: 2, 5, 8, 1, 9, 4, 6, 3.
Output atteso: somma 38; media 4.75; minimo 1; massimo 9; pari 4.
Funzioni richieste: acquisisci_numeri(), analizza_numeri(numeri) che restituisce una tupla,
main().
'''
def acquisisci_numeri():
    lista = []
    for i in range(8):
        while True:
            while True:
                try:
                    voto = int(input("Inserisci numero intero: "))
                    break
                except ValueError:
                    print("Errore, reinserire")
            if not 10 >= voto >= 0:
                print("Errore, il valore deve essere compreso tra 2 e 10")
            else:
                break
        lista.append(voto)
    return tuple(lista)

def analizza_numeri(tupla):
    print("===\tINIZIO ANALISI DATI\t===")
    lista = []
    somma = sum(tupla)
    media = sum(tupla)/len(tupla)
    minimo = min(tupla)
    massimo = max(tupla)
    pari = len(list(filter(lambda x: x % 2 == 0, tupla )))

    lista.append(somma)
    lista.append(media)
    lista.append(minimo)
    lista.append(massimo)
    lista.append(pari)

    return tuple(lista)

def main():
    tupla = (acquisisci_numeri())
    tupla_dati = (analizza_numeri(tupla))
    print(f"Somma {tupla_dati[0]}; media {tupla_dati[1]}; minimo {tupla_dati[2]}; massimo {tupla_dati[3]}; pari {tupla_dati[4]}")


if __name__ == "__main__":
    main()