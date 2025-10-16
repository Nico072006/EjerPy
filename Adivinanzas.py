import random

print("Adivina Adivinador")

Numero = random.randint(1, 50)  
intentos = 7 

while intentos > 0:
    intento = int(input("Escribe el número: "))
    if intento < Numero:
        print("Sube")
    elif intento > Numero:
        print("Baja")
    else:
        print("¡Lo lograste!")
        break  
    
    intentos -= 1 
if intentos == 0:
    print("Se te acabaron los intentos. El número era {Numero}.")
