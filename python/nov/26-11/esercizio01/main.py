def stampa_lista(lista):
    for dato in lista:
        print(dato, end=" ")
    print("")


def main() :
    originale = [20, -999, 30, 20 ,10, 25]

    print("Lista originale:", end=" ")
    stampa_lista(originale)

    copia = originale.copy()
    copia.pop(1)
    copia.insert(1, 0)

    print("Lista copia:", end=" ")
    stampa_lista(copia)
    valide = list(filter(lambda n: n != -999, originale))

    print("Lista valide: ", end=" ")
    stampa_lista(valide)

    print(f"Numero: {len(valide)} | Somma: {sum(valide)} | Min: {min(valide)} | Max: {max(valide)} | Media: {sum(valide)/len(valide)}")
    elemento_ricercato = int(input("inserisci il numero da ricercare: "))

    print(f"{elemento_ricercato}: {valide.count(elemento_ricercato)} occorrenze, primo indice {valide.index(elemento_ricercato)}")
    soglia = int(input("inserisci il numero soglia: "))

    print("Sopra soglia:", end=" ")
    stampa_lista(list(filter(lambda n: n >= soglia, valide)))

    print("Fahrenheit: ", end=" ")
    stampa_lista(list(map(lambda n: n*9/5 + 32, valide)))

    lista_crescente = sorted(valide)
    lista_decrescente = sorted(valide, reverse = 1)
    
    print("Crescente: ", end=" ") 
    stampa_lista(sorted(valide))

    print("Decrescente: ", end=" ")
    stampa_lista(sorted(valide, reverse = 1))

    print("Unique: ", end=" ")
    stampa_lista(list(set(valide)))

    print("Al contrario: ", end=" ")
    stampa_lista(valide[::-1])

if __name__ == "__main__":

    main()