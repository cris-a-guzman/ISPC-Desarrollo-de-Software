# DICCIONARIOS PAGINA 100
# Escribir un programa que administre el inventario de una tienda.
# El programa debe permitir agregar nuevos productos, actualizar
# Las cantidades de productos existentes
# mostrar el inventario actual

# USAR TKINKER



import tkinter as tk


########################################################################################################
#                                       TKINTER                                                        #
########################################################################################################
root = tk.Tk()
root.title("Inventario")
root.geometry("600x400")

# Contenedor principal
contenedor = tk.Frame(root)
contenedor.pack(fill="both", expand=True)

# Frames izquierdo y derecho
frame_izq = tk.Frame(contenedor, bg="lightblue", width=400)
frame_der = tk.Frame(contenedor, bg="lightgreen")
frame_agregar = tk.Frame(contenedor, bg="lightyellow", height=100)


frame_izq.grid(row=0, column=0, sticky="ns")
frame_der.grid(row=0, column=1, sticky="nsew")
frame_agregar.grid(row=2, column=0, columnspan=2, sticky="nsew")



# Configurar expansión
contenedor.columnconfigure(1, weight=1)
contenedor.rowconfigure(0, weight=1)
contenedor.rowconfigure(2, minsize=100)
frame_agregar.columnconfigure(1, weight=1)
frame_agregar.columnconfigure(2, weight=1)
frame_agregar.rowconfigure(2, weight=1)


# (Opcional) fijar ancho del frame izquierdo
frame_izq.grid_propagate(False)

# Widgets DENTRO de los frames (NO en contenedor)
etiqueta_productos = tk.Label(frame_izq, text="Productos en existencias", bg="lightyellow")
etiqueta_cantidades = tk.Label(frame_der, text="Cantidades", bg="lightblue")
etiqueta_agregar = tk.Label(frame_agregar, text="Agrega algun producto", bg="lightgreen")



etiqueta_productos.pack(padx=10, pady=10)
etiqueta_cantidades.pack(padx=10, pady=10)
####################################################################################################
#                                          Programa                                                #
####################################################################################################

inventario = [
    {"nombre": "Manzana", "cantidad": 12},
    {"nombre": "Banana", "cantidad": 4},
    {"nombre": "Naranja", "cantidad": 37}
]

productos = []
cantidades = []
def mostrar_productos():
    for i in inventario:
        productos.append(i["nombre"])
        print(f"Los productos que tenemos son: {i['nombre']}")

        etiqueta_producto = tk.Label(frame_izq, text=i["nombre"], bg="lightblue")
        etiqueta_producto.pack()


def mostrar_cantidad():
    for i in inventario:
        cantidades.append(i["cantidad"])
        etiqueta_cantidad = tk.Label(frame_der, text=i["cantidad"], bg="lightgreen")
        etiqueta_cantidad.pack()


##################################################################################################
#               Agregar producto

# Etiquetas 
etiqueta_nombre = tk.Label(frame_agregar, text="Escriba el nombre del producto")
etiqueta_cifra = tk.Label(frame_agregar, text="Escriba la cantidad")

# Entrada
entrada_nombre = tk.Entry(frame_agregar) # Creamos la ventana
entrada_nombre.config(fg="blue", bg="lightgray", font=("Arial", 12))

entrada_cifra = tk.Entry(frame_agregar)
entrada_cifra.config(fg="blue",bg="lightgray", font=("Arial", 12))

# etiqueta_agregar.pack(padx=10, pady=10)
etiqueta_cifra.grid(row=0, column=2)
etiqueta_nombre.grid(row=0, column=1)

entrada_cifra.grid(row=1, column=2)
entrada_nombre.grid(row=1, column=1)
def borrar_elementos_pantalla():
    for widget in frame_izq.winfo_children()[1:]:
        widget.destroy()
    for widget in frame_der.winfo_children()[1:]:
        widget.destroy()


    etiqueta_productos.pack(padx=10, pady=10)
    etiqueta_cantidades.pack(padx=10, pady=10)

def agregar_producto():
    texto = entrada_nombre
    if texto == "":
        print("La entrada esta vacia")
        return # Esto no funciona, hay que sanitizar un poco
    try:
        cantidad = int(entrada_cifra.get())
        print(cantidad)
        nombre = entrada_nombre.get()
        print(nombre)
        etiqueta_nombre.config(text="FUNCIONA")
        inventario.append({
            "nombre": nombre,
            "cantidad": cantidad
        })
        entrada_nombre.delete(0, tk.END)
        entrada_cifra.delete(0, tk.END)
        borrar_elementos_pantalla()
        mostrar_cantidad()
        mostrar_productos()
        print(inventario)
    except ValueError:
        print("Debe ingresar un numero")

        
   
# Botones
boton = tk.Button(frame_agregar, text="Agregar", command=agregar_producto)
boton.config(fg="black", bg="lightgreen", font=("Arial", 12)) # Le damos estilo
boton.grid(row=2, column=1)
mostrar_cantidad()
mostrar_productos()
root.mainloop()