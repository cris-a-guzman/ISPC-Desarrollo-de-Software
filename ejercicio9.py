# Dividir dos input dados por el usuario

while True:
    numero = int(input("Ingresa un numerador "))
    if type(numero) == int:
        break
    print("Ingresa un numero salame")

while True:
    numero2 = int(input("Ingresa el denominador "))
    if type(numero2) == int and numero2 != 0:
        break

    print("Ingresa un numero o que sea diferente de 0, qsy que hiciste")
division = numero / numero2
print(f"{numero} / {numero2} = {division}")