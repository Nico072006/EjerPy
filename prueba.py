"""Tipos de datos 
Numericos=Int-Float 
texto=char-String
Boolean=T-F
Complejos"""

"""Numero=4
print (Numero)
print(type(Numero))"""

"""
def suma(a,b):
    res=a+b
    return res
def resta(a,b):
    res=a-b
    return res
def multi(a,b):
    res=a*b
    return res
def divi(a,b):
    res=a/b
    return res

while True:
    print ("Calculadora")
    print ("1.Suma")
    print ("2.Resta")
    print ("3.Multiplicacion")
    print ("4.Divixion")



    E=int(input("Escribe la opcion "))


    numero1=int(input("Escriba su numero 1:"))
    numero2=int(input("Escriba su numero 2:"))


    if E==1:
        res=suma(numero1,numero2)
        print(res)
    elif E==2:
        res=resta(numero1,numero2)
        print(res)
    elif E==3:
        res=multi(numero1,numero2)
        print(res)
    elif E==4:
        if numero1==0:
            print("no se puede dividir por 0")
        elif numero2==0:
            print("no se puede dividir entre 0")
        else:
            res=(numero1,numero2)
            print(res)
    else:
        print("No Funciona")

"""

"""
nombres=["Maria","Pedro","Ana","Juan","Leon","Ines"]
print(type(nombres))
print(nombres[:])
"""
"""
nombres=["Maria","Pedro","Ana","Juan","Leon","Ines"]
nombres.append("Andres") #Agrega al final 
nombres.insert(1,"Aliz")#Agrega en la posicion
nombres.extend(["Pepe","Pablo"])*3#Añade una lista
n=nombres+nombres2
print(n)
nombres.remove("Juan")#Elimina 
nombres.sort(reverse=True)#Ordena la lista  #Reservse True de mayor a menor 
print(nombres[:])
"""
nombres=("Maria","Pedro","Ana","Juan","Leon","Ines")
nombres1=list(nombres)
print(type(nombres1))

#Diccionarios
paises={"Alemania":"Berlin","Francia":"Paris","España":"Madrid"}
print(paises["Alemania"])