Texto=input("Escribe una palabra:").lower()

for letras in set (Texto):
    if letras.isalpha():
        print(f"Tu Texto tiene {Texto.count(letras)}'{letras}'")



"""lower todo a minuscula"""
"""El isalpha()método devuelve Verdadero si todos los caracteres son letras del alfabeto (az)."""
"""count() se utiliza para contar el número de veces que aparece un elemento específico dentro de una secuencia"""
"""f"..." → permite poner variables dentro de {}."""