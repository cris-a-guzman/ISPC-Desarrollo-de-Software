# Contar los caracteres de una cadena de texto usando FOR

cadena = str(input(" Ingresa algo y te cuento cuantos caracteres tiene "))

cantidad = 0
for i in list(cadena):
    cantidad += 1
print(cantidad)