# DICCIONARIOS PAGINA 100
# Escribir un programa que administre el inventario de una tienda.
# El programa debe permitir agregar nuevos productos, actualizar
# Las cantidades de productos existentes
# mostrar el inventario actual

inventario = {}
def mostrar_inventario():
    if inventario:
        print(f"\nInventario Actual:")
        for producto, cantidad in inventario.items():
            print(f"{producto}: {cantidad}")
    else:
        print("\nEl inventario esta vacio")

while True:
    print("\nOpciones:")
    print("1. Agregar nuevo producto")
    print("2. Actualizar Cantidad de un producto")
    print("3. Mostrar inventario")
    print("4. Salir")
    opcion = input("Elige una opcion (1-4):")
    if opcion == "1":
        producto = input("Nombre del nuevo producto: ").strip()
        if producto in inventario:
            print("El producto ya existe en el inventario")
        else:
            try:
                cantidad = int(input("Cantidad: "))
                if cantidad < 0:
                    print("La cantidad no puede ser negativa.")
                else:
                    inventario[producto] = cantidad
                    print(f"Producto '{producto}' Agregado con cantidad {cantidad}.")
            except ValueError:
                print("Debes ingresar un numero valido para la cantidad.")
    elif opcion == "2":
        producto = input("Nombre del producto a actualizar: ").strip()
        if producto in inventario:
            try:
                cantidad = int(input("Nueva cantidad: "))
                if cantidad < 0:
                    print("La cantidad no puede ser negativa.")
                else:
                    inventario[producto] = cantidad
                    print(f"Producto '{producto} actualizado con cantidad {cantidad}")
            except ValueError:
                print("Debes ingresar un numero valido para la cantidad.")
        else:
            print("El producto no existe en el inventario")
    elif opcion == "3":
        mostrar_inventario()
    elif opcion == "4":
        print("Saliendo del programa...")
        break
    else:
        print("Opcion invalida, debes elegir entre 1 y 4.")