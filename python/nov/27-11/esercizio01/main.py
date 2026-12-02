# ? Task A

'''

numeri = [8, 3, 5, 3, 1]
copia = numeri.copy()
print(numeri.count(3))      --> 2
print(numeri.index(3))      --> 3
copia.sort()
print(copia)                --> [1, 3, 3, 5, 8]
copia.reverse()             
print(copia)                --> [8, 5, 3, 2, 1]
copia.pop(1)
print(copia)                --> [8, 3, 2, 1]
print(numeri)               --> [8, 3, 5, 3, 1]

'''

# ? Task B

def parte_b ():
    articoli = ["penna", "quaderno", "gomma", "penna"]
    print(articoli)
    articoli.append(str(input("Inserisci prodotto:")))
    print(articoli)
    articoli.extend(["righello", "matita"])
    print(articoli)
    articoli.insert(1, "astuccio")
    print(articoli)
    articoli.pop(articoli.index("penna"))
    print(articoli)
    valore_rimosso = articoli[-1]
    articoli.pop()
    print(articoli)
    print(valore_rimosso)
    articoli.clear()
    print(articoli)

# ? Task C

def bonus(x):
    if x + 1 <= 10:
        return x + 1
    else:
        return x

def main():
    
    print("=== AVVIO PROGRAMMA ===")

    while True:
        try:
            n_studenti = int(input("Inserisci il numero degli studenti: "))
            break
        except ValueError:
            print("Errore, solo numero accettati:")
            

    for studente in range(n_studenti):
        stringa_voti = str(input("Inserisci voti studente separato da una virgola o punto e virgola: "))
        stringa_voti.replace(";", ",")
        lista = stringa_voti.split(",")
        print(lista)
        voti = list(map(lambda x: int(x), lista))
        sufficienti = list(filter(lambda x: x >= 6, voti))
        voti_bonus = list(map(lambda x:bonus(x), voti))

        print(f"Voti originali: {voti}\nVoti sufficienti: {sufficienti}\nVoti con bonus: {voti_bonus}\nMedia dei voti originali: {sum(voti)/len(voti)}\nNumero voti sufficienti: {len(sufficienti)}")




if __name__ == "__main__":
    main()