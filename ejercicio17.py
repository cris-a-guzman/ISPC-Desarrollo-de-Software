# Generar un numero aleatorio entre 1 y 100 y permitir al usuario 
# adivinar el numero
# Debes brindar pistas (EJ numero es mayor, es menor etc)

import random

x = random.randint(1,100)
intentos = 0

numEncontrado = False
while numEncontrado == False:
    numUs = int(input(" Ingresa el numero que crees que es "))
    intentos += 1
    if numUs > x:
        print(f" {numUs} es mayor que el numero secreto ")
        
        
    elif numUs < x:
        print(f" {numUs} es menor que el numero secreto")
       
       
    elif numUs == x:
        print(" ENCONTRASTE EL NUMERO")
        numEncontrado = True
        print(f" ERA {x}")
        print(f" Tuviste {intentos} intentos")
    else:
        print("Intenta de nuevo locotron")

