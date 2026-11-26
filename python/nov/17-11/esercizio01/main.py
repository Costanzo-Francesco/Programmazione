def prendiLibro():
    return  str(input("Inserisci il nome del nuovo libro: ")).strip().capitalize()

def visualizzaLibri(lista):
    indice = 1
    for elemento in lista:
        print(f"{indice}. {elemento}")
        indice += 1

def aggiungiLibro(lista):
    nuovoLibro = prendiLibro()
    lista.append(nuovoLibro)

def eliminaLibro(lista):
    libroEliminato = prendiLibro()
    lista.remove(libroEliminato)

def ordinaLibri(lista):
    lista.sort()

def eliminaUltimo(lista):
    lista.pop()

def cercaLibro(lista):
    
def main() :

    libreria = []

    while True:
        while True:
            print("\n=== BIBLIOTECA ===")
            print("1. Visualizza libri")
            print("2. Aggiungi libro")
            print("3. Elimina libro")
            print("4. Cerca libro")
            print("5. Inserisci libro in posizione")
            print("6. Ordina libri")
            print("7. ELimina ultimo libro")
            print("8. Esci")

            try:
                scelta = int(input("\nInserisci scelta:"))
                break
            except ValueError:
                print("ERRORE REINSERISCI")
        
        if scelta == 1:
            visualizzaLibri(libreria)
        elif scelta == 2:
            aggiungiLibro(libreria)
        elif scelta == 3:
            eliminaLibro(libreria)
        elif scelta == 4:
            cercaLibro(libreria)
        elif scelta == 5:
            inserisciLibro(libreria)
        elif scelta == 6:
            ordinaLibri(libreria)
        elif scelta == 7:
            eliminaUltimo(libreria)
        elif scelta == 8:
            return
        else:
            print("Errore, reinserisci")


if __name__ == "__main__":
    main()