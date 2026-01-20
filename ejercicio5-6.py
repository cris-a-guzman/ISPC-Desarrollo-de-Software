# Ejercicio 5 
# Escribir un programa que pida al usuario el radio de un circulo y calcular el area
PI = 3.1415926
radio = int(input("Escribi el radio del circulo, en numeros (ej 3,5,1,10)"))
# print(type(radio))
area = PI * (radio **2)
print(f"El area del circulo es: {area}")

###############################################
# Ejercicio 6
# Convertir grados celsius a Fahrenheit

x = int(input("Escribi los grados celsius en numeros"))
fahrenheit = (x * 9 / 5) + 32
print(f"{x} Grados Celsius equivalen a {fahrenheit} grados Fahrenheit")
