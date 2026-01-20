# Dada la siguiente lista
amigos = ["Ana", "Monica", "Jose", "Camila", "Raquel", "Matias"]
# Devolver la posicion de Matias LISTO
# Devolver la misma lista pero añadir a Juan y Andres (Amigos de la infancia) LISTO
# Agregar un nuevo amigo "Maria" y devolver el numero de amigos LISTO
# Eliminar el ultimo elemento amigo y devolver el nombre del amigo eliminado LISTO
# Devolver un arreglo ordenado alfabeticamente LISTO
amigos_infancia = ["Juan", "Andres"]
posicion = 0
for i in amigos:
    print(f" Amigos: {i}")
    posicion +=1
    if i.lower() == "matias":
        print(f" Matias esta en la posicion {posicion}")

listaNueva = amigos + amigos_infancia
print(f" Lista con amigos de la infancia {listaNueva}")

posicion = 0
listaNueva.append("Maria")
for i in amigos:
    posicion += 1

print(f" Lista Nueva {listaNueva} hay {posicion} elementos en la lista")

listaNueva.sort()
print(f" Ordenamos alfabeticamente {listaNueva}")

print(f" Borramos el ultimo amigo {listaNueva.pop()}")

