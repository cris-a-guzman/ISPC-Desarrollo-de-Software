# Escriba una funcion que permita calcular el factorial de un numero

while True:
    numero = int(input("Ingresa un numero "))
    if type(numero) == int:
        break
    print("Ingresa un numero salame")
factorial = 1
lista_numeros = []
lista_numeros2 = " "

for numero in range(numero, 0, -1):
    lista_numeros.append(numero)
    factorial = factorial * numero



print(f"El factorial de {numero} se descompone como {lista_numeros} y su resultado es {factorial}")
print(lista_numeros2)
print(factorial)

