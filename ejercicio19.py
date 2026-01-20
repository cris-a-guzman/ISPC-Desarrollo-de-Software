# Crear una lista de numeros desordenados y ordenarla en forma ascendente y descendente
# .sort
lista = [80, 64, 59, 27, 70, 82, 36, 7, 34, 61]
cantidad = 0
for i in lista:
    cantidad = cantidad +1
print(f"hay {cantidad} numeros en la lista")

print(f"La lista original es esta: {lista}")

print("La voy a ordenar por menor a mayor")

for i in range(1,3,1):
    print(".")

lista.sort()
print(lista)

print("La queres de mayor a menor?, bueno:")
for i in range(1,3,1):
    print(".")
lista.reverse()
print(lista)