# Escribir una funcion que transforme un numero entero a binario

# print(" ", '\n'
#       "Este es un programa para transformar binarios a enteros o enteros a binarios")
# print("Que te gustaria hacer?", '\n'
#       "Elija 1 para > Entero a Binario", '\n'
#       "Elija 2 para > Binario a Entero")



def validar_entrada ():
    entrada = int(input())
    if entrada != 1 and entrada != 2:
        raise ValueError("La entrada puede ser solo 1 o 2, segun la opcion que desee")
    return "Opcion invalida"

# validar_entrada()

def bin_int():
    print("Ingrese un numero:")
    num = int(input())
    print(bin(num)[2:])

def int_bin():
    print(
        "Ingrese un numero:\n"
        "Solo puede ingresar numeros 0 y 1 (binario)"
    )

    while True:
        num = input()

        for i in num:
            if i not in ("0", "1"):
                print("El número no es binario, intente de nuevo")
                break
        else:
            return int(num, 2)

bin_int()
int_bin()

