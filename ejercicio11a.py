# Encontrar el mayor de los 3 numeros
numero1 = 10
numero2 = 9
numero3 = 11

if numero1 > numero2:
    if numero1 > numero3:
        print(f" {numero1} es el numero mas grande")
    else:
        print(f" {numero3} es el numero mas grande")
elif numero2 > numero3:
    print(f" {numero2} es el numero mas grande")
else:
    print(f" {numero3} es el numero mas grande")