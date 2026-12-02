'''
Data la tupla ("rosso", "blu", "verde", "rosso", "giallo", "rosso"), chiedere un colore e stampare
quante volte compare e l'indice della prima occorrenza. Gestire la ricerca di un colore assente
senza generare errori.
Input: rosso (oppure nero per verificare il caso assente).
Output atteso: 3 occorrenze; primo indice 0. Per nero: 0 occorrenze; colore non trovato.
Funzioni richieste: cerca_colore(colori, colore) che restituisce (conteggio, indice), usando -1 se
assente, main().
'''

def cerca_colore(colori, colore):
    try:
        return colori.count(colore), colori.index(colore)
    except ValueError:
        return colori.count(colore), -1

def main():

    colori = ("rosso", "blu", "verde", "rosso", "giallo", "rosso")
    conteggio, indice = cerca_colore(colori, str(input("Inserisci un colore da ricercare: ")) )
    print(f"{conteggio} occorrenze; primo indice {indice}")

if __name__ == "__main__":
    main()