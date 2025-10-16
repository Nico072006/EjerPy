while True:
    print("Condiciones Para Tu Contraseña \n " \
    "1.Caracteres 8 \n"\
    "2.Mayuscula 1 \n "\
    "3.Minuscula 1 \n "\
    "4.Numero 1 \n "\
    "5.Caracter 1")
    ContraValid = input("Escribe tu contraseña:")
    if len(ContraValid) >8:
        if sum(C.isdigit () for C in ContraValid) >=1:
            if any(C.isupper () for C in ContraValid):
                print("Correcto")
                break
    print("Incorrecto")
    



"""Ese any comprueba los elementos de una lista"""
"""isupper Conprueba si el texto o cuantas del texto tienen mayuscula """
"""islower sirve para ver si hay minusculas en el texto"""
"""isdigit si hay digitos en el texto"""

 