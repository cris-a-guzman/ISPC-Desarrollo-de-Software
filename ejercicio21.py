# Crear una tupla y verificar si el numero ingresado por el usuario existe dentro de la lista

tupla = (2, 7, 5, 3, 5, 9, 2, 6, 8)

while True:
    numero_usuario = int(input(" Ingresa un numero del 1 al 10"))
    if numero_usuario > 0 and numero_usuario < 11:
        break
    print("ingresa un numero valido")

if tupla.count(numero_usuario) > 1:
    print(f" Tu numero elegido ({numero_usuario}) existe en mi lista y aparece {tupla.count(numero_usuario)} veces")
else:
    print(" Tu numero no existe en mi lista")
    