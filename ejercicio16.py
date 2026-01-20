# Contar las vocales de una cadena de texto

cadena = str(input(" Ingresa un texto y te cuento la cantidad de vocales ")).lower()
vocales = 0
for i in list(cadena):
    if i == "a" or i == "e" or i == "i" or i == "o" or i == "u":
        vocales += 1
print(f"Hay {vocales} Vocales en el texto")