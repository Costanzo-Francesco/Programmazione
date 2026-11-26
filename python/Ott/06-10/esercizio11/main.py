import math

def calcoloDistanza(x1,x2,y1,y2):
    distanza = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    return distanza

def stampaRisultato(risultato):
    print(risultato)

def acquisisciDati():
    x = float(input("x: "))
    y = float(input("y: "))
    return x, y

def main ():
    print("PROGRAMMA PER CALCOLO COORDITNATE")
    print("Inserisci il primo punto")
    x1,y1 = acquisisciDati()
    print("Inserisci il primo punto")
    x2, y2 = acquisisciDati()
    print(f"Punto 1:({x1},{y1}).\nPunto 2:({x2},{y2})")
    stampaRisultato(calcoloDistanza(x1,x2,y1,y2))

main()

