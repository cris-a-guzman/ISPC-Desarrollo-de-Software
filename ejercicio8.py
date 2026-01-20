########
# Verificar si el numero ingresado es par o impar

while True:
    numero = int(input("Ingresa un numero mayor a 0 "))
    if numero > 0:
        break
    print("Ingresa un numero mayor a 0 burro ")

division = numero % 2
if division == 0:
    print(f"{numero} es par")
else:
    print(f"{numero} es impar")