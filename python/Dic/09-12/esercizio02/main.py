
def carica_studenti():
    studenti = []

    n = int(input("Quanti studenti vuoi registrare? "))

    while n < 1:
        print("Devi inserire almeno uno studente.")
        n = int(input("Quanti studenti vuoi registrare? "))

    for i in range(n):
        print("\nStudente", i + 1)

        cognome = input("Inserisci il cognome: ")

        voto = float(input("Inserisci il voto (da 1 a 10): "))
        while voto < 1 or voto > 10:
            print("Voto non valido!")
            voto = float(input("Inserisci il voto (da 1 a 10): "))

        studenti.append((cognome, voto))

    return studenti


def statistiche(studenti):
    somma = 0
    sufficienti = 0
    insufficienti = 0
    massimo = studenti[0][1]

    for studente in studenti:
        cognome = studente[0]
        voto = studente[1]

        somma += voto

        if voto >= 6:
            sufficienti += 1
        else:
            insufficienti += 1

        if voto > massimo:
            massimo = voto

    media = somma / len(studenti)

    return (media, sufficienti, insufficienti, massimo)


def filtra_insufficienti(studenti):
    insufficienti = []

    for studente in studenti:
        if studente[1] < 6:
            insufficienti.append(studente)

    return insufficienti


def trova_migliori(studenti, massimo):
    migliori = []

    for studente in studenti:
        if studente[1] == massimo:
            migliori.append(studente[0])

    return migliori


def main():
    studenti = carica_studenti()

    media, sufficienti, insufficienti, massimo = statistiche(studenti)

    print("\n--- STATISTICHE DELLA CLASSE ---")
    print("Media:", round(media, 2))
    print("Studenti sufficienti:", sufficienti)
    print("Studenti insufficienti:", insufficienti)

    # Filtraggio degli insufficienti
    da_recuperare = filtra_insufficienti(studenti)

    if len(da_recuperare) == 0:
        print("\nNessuno studente deve recuperare.")
    else:
        print("\nDa recuperare:")
        for studente in da_recuperare:
            print(studente[0], "(", studente[1], ")")


    migliori = trova_migliori(studenti, massimo)

    print("\nMigliori:", migliori   )


if __name__ == "__main__":
    main()