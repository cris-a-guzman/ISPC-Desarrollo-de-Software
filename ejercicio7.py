# Escribir un programa que solicite una nota numerica entre 0 y 100 y que muestre
# En pantalla un mensaje segun la escala 


while True:
    nota = int(input("Ingresa tu nota, entre 0 y 100 "))
    if nota > 0 and nota < 100:
        break
    print("Valor incorrecto, intenta de nuevo ")


if nota >= 90:
    print("Excelente")
elif nota >= 70 and nota < 90:
    print("Aprobado")
elif nota < 70:
    print("Desaprobado, Burro de mierda")