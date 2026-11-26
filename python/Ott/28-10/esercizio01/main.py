# 3 funzioni:
# 1. acquisire il valore
# 2. acquisire i dati
# 3. produrre i risultati
import funzioniEsterne
def stampa_risultati(merci, cont):
    print("Le merci costano:")
    for merce in merci:
        print(f"- {merce}")
    print(f"Invece le merci che superano il valore prefissato sono: {cont}")

def main ():
    valore_prefissato = float(input("Inserisci un prezzo sopra il quale contare prodotti maggiori di esso: "))
    merci, cont = funzioniEsterne.prendiValori(valore_prefissato)
    stampa_risultati(merci, cont)





if __name__ == "__main__":
    main()