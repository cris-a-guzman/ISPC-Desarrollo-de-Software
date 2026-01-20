# Escriba una funcion que reciba una lista de numeros y devuelva el promedio

import random
lista_numeros = []

y = random.randint(5,15)


# Esto equivale al input del usuario
for i in range(1,y,1):
    x = random.randint(1,10)
    lista_numeros.append(x)

# la funcion empieza aca

def promedio():
    suma = 0
    for num in lista_numeros:
        suma = suma + num
    tamaño = 0
    for i in lista_numeros: # Para ver que tamaño tiene la lista
        tamaño = tamaño + 1
    
    promedio = float(suma / tamaño)

    print(f"El promedio de la lista ingresada es {float(promedio)}, el tamaño de la lista es de {tamaño} elementos")
    print(f"La lista estaba compuesta por los siguientes numeros: {lista_numeros}")

promedio()

    



