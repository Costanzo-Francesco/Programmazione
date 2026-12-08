
def carica_temperature(settimana):
    print("===\tACQUISIRE TEMPERATURE\t===")
    lista = []
    for giorno in settimana:
        print(f"TEMPERATURA PER {giorno.upper()}")
        while True: 
            try:
                temperatura = int(input("Inserisci la temperatura:"))
                if -30 <= temperatura <= 50:
                    lista.append(temperatura)
                    break
                else:
                    print("Errore, massimo 50 minimo -30")
            except ValueError:
                print("Errore, reinserisci")
    return lista

def calcola_media(temperature):
    return sum(temperature)/len(temperature)

def analizza_temperature(settimana, temperature, media):

    lista = []
    temperatura_max = max(temperature)
    giorno = settimana[temperature.index(temperatura_max)]
    conteggio = len(list(filter(lambda x: x > media, temperature)))
    lista.append(temperatura_max)
    lista.append(giorno)
    lista.append(conteggio)
    return tuple(lista)

def main():
    settimana = ("Lunedì", "Martedì", "Mercoledì", "Giovedì", "Venerdì", "Sabato", "Domenica")
    temperature = carica_temperature(settimana)
    media = calcola_media(temperature)
    analisi = analizza_temperature(settimana, temperature, media)
    print("Temperature: ", temperature)
    print("media: ", media)
    print("Post-Analisi: ", analisi)

if __name__ == "__main__":
    main()
