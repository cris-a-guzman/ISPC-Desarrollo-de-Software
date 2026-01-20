# Crea una lista que cuente la cantidad de veces que aparece el numero ingresado por el usuario

import random
lista = []
x = 0
for i in range(0,15,1):
    x = random.randint(1,10)
    lista.append(x)
    
while True:
    numero_usuario = int(input(" Ingresa un numero y te digo cuantas veces aparece en mi lista, tiene que ser entre 1 y 10"))
    if numero_usuario > 0 or numero_usuario < 11:
        break
    print(" Ingresa un valor valido")


print(f"Tu numero es {numero_usuario} y aparece repetido en mi lista {lista.count(numero_usuario)}")

print(lista)