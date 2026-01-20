# El usuario elige entre unas categorias y se le muestra un mensaje personalizado segun la categoria elegida

while True:
    categoria = input("Ingresa una categoria: " \
"- Adolescente " \
"- Adulto " \
"- Adulto mayor - niño ").lower()
    if categoria == "adolescente" or categoria == "adulto" or categoria == "adulto mayor" or categoria == "niño":
        break
    print("Elegi unas de las categorias que te di salame ")


match categoria:
    case "adolescente":
        print("sos un ",categoria)
        pass
    case "adulto":
        print("sos un ",categoria)
        pass
    case "adulto mayor":
        print("sos un ",categoria)
        pass
    case "niño":
        print("sos un ",categoria)
        pass
    



