# Pedir al usuario un numero del 1 al 7 y mostrar el dia de la semana correspondiente

while True:
    num = int(input("Ingresa un numero del 1 al 7 "))
    if num >= 1 and num <= 7:
        break
    print("Te dije que pongas un numero del 1 al 7 boludito ")

match num:
    case 1:
        print("Elegiste el dia 1, o sea Lunes")
        pass
    case 2:
        print("Elegiste el dia 2, o sea Martes")
        pass
    case 3:
        print("Elegiste el dia 3, o sea el Miercoles")
        pass
    case 4:
        print("Elegiste el dia 4, o sea el Jueves")
        pass
    case 5:
        print("Elegiste el dia 5, o sea el Viernes")
        pass
    case 6:
        print("Elegiste el dia 6, o sea el Sabado")
        pass
    case 7:
        print("Elegiste el dia 7, o sea, el Domingo")
        pass