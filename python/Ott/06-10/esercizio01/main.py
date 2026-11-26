def somma(a,b) :
    return a + b

def sottrazione (a, b):
    return a - b

def moltiplicazione (a, b):
    return a * b

def divisione (a, b):
    while True:
        try:
            ris =  a/b
            return ris
        except ZeroDivisionError:
            print("Errore: ZeroDivisionError")
            print("Reinserisci le cifre")
            a = float(input("Inserisci il primo numero: "))
            b = float(input("Inserisci il primo numero: "))

def modulo (a,b):
    return a % b

print("Calcolatrice")
num1 = float(input("Inserisci il primo numero: "))
operatore = str(input("Inserisci l'operatore: "))
num2 = float(input("Inserisci il secondo numero: "))
while True:
    if operatore == "+" :
        print(somma(num1,num2))
        break
    elif operatore == "-" :
        print(sottrazione(num1,num2))
        break
    elif operatore == "*" :
        print(moltiplicazione(num1,num2))
        break
    elif operatore == "/" :
        print(divisione(num1,num2))
        break
    elif operatore == "%" :
        print(modulo(num1,num2))
        break
    else:
        print("Nessun valore selezionato, reinserire")
        operatore = str(input("Inserisci l'operatore: "))