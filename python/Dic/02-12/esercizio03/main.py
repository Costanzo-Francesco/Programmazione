'''
Acquisire due punti rappresentati da tuple (x, y).
Determinare il punto medio, la differenza tra
le ascisse e la differenza tra le ordinate (secondo punto meno primo punto). Restituire il punto
medio come tupla.
Input: P1 (2, 4) e P2 (8, 10).
Output atteso: punto medio (5.0, 7.0); differenze (6, 6).
Funzioni richieste: acquisisci_punto(), calcola_punto_medio(p1, p2), calcola_differenze(p1, p2),
main().
'''
def acquisisci_punto():
    
    lista = []
    while 1:    
        try:
            coordinataX = float(input("Inserisci la coordinata per X: "))
            coordinataY = float(input("Inserisci la coordinata per Y: "))
            break
        except ValueError:
            print("Errore, deve essere un numero")

    lista.append(coordinataX)
    lista.append(coordinataY)

    return tuple(lista)

def calcola_punto_medio(p1, p2):
    
    lista = []
    lista.append((p1[0] + p2[0]) / 2)
    lista.append((p1[1] + p2[1]) / 2)
    return tuple(lista)

def calcola_differenze(p1, p2):
    
    lista = []
    lista.append(p2[0] - p1[0])
    lista.append(p2[1] - p1[1])
    return tuple(lista)

def main():
    
    print("Inserisci coordinate punto 1")
    p1 = (acquisisci_punto())
    print("Insersci coordinate punto 2")
    p2 = (acquisisci_punto())
    print(f"p1: ({p1[0]},{p1[1]})\np2: ({p2[0]},{p2[1]})")
    punto_medio = (calcola_punto_medio(p1, p2))
    print(f"punto medio: ({punto_medio[0]}, {punto_medio[1]})")
    differenza = (calcola_differenze(p1, p2))
    print(f"differenza: ({differenza[0]}, {differenza[1]})")


if __name__ == "__main__":
    main()