# Escribir un programa que solicite al usuario el precio y
# la cantidad de un producto
# Clasificar el producto como caro si el precio es mayor a 100
# O Si la cantidad es menor a 10 y el precio es mayor a 50 
# De lo contrario clasificarlo como "Barato"
# Pag 77
while True:
    cantidad = int(input(" Ingresa la cantidad del producto "))
    precio = int(input(" Ingresa el precio total "))
    if cantidad > 0 and precio > 0:
        break
    print(" Ingresa un valor correcto ")

if precio > 100 or ((cantidad < 10) and (precio > 50)):
    print(" Ta caro ")
else:
    print(" Ta barato ")
