# Escribir un programa que solicite tres lados de un triangulo
# Indicar si es equilatero, isosceles o escaleno

# 3 lados iguales = Equilatero
# 2 lados iguales = isosceles
# Todos los lados diferentes = escaleno

while True:
    lado1 = int(input(" Ingrese el lado 1 del triangulo "))
    if  lado1 > 0 and type(lado1) == int:
        break
    print(" Ingresa un valor mayor a 0 y en tipo numerico ")

while True:
    lado2 = int(input(" Ingresa el lado 2 del triangulo "))
    if lado2 > 0 and type(lado2) == int:
        break
    print(" Ingresa un valor mayor a 0 y en tipo numerico ")
while True:
    lado3 = int(input(" Ingresa el valor del lado 3 del triangulo "))
    if lado3 > 0 and type(lado3) == int:
        break
    print(" Ingresa un valor mayor a 0 y en tipo numerico ")

if lado1 == lado2:
    if lado1 == lado3:
        print(" Me pasaste los datos de un triangulo Equilatero ")
    else:
        print(" Me pasaste los datos de un triangulo Isosceles ")
elif lado2 == lado3:
    print(" Me pasaste los datos de un triangulo Isosceles ")
elif lado1 == lado3:
    print( "Me pasaste los datos de un triangulo Isoceles ")
else:
    print(" Me pasaste un triangulo Escaleno ")
