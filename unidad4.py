productos = []

# menu 
def menu():
    print (
        "1. Cargar producto\n" 
        "2. Ver lista de Productos\n"
        "3. Exportar lista de prodcutos en txt\n"
        "4. Salir\n"
    )

# Cargar prodcuto 
def cargar_producto():
    nombre = input("ingrese nombre del producto:  ")
    precio = input("ingrese el precio: $")
    codigo = input("ingrese el codigo del producto:  ")

    producto = {
    "nombre": nombre,
    "precio": precio,
    "codigo": codigo
    }
 
    productos.append(producto)
    print("producto cargado")

# listar productos

def listar_productos():
    if(len(productos)== 0):
        print ("#aun no hay productos cargados.")
        return
    print(productos)
    # listar productos

def exportar_productos():
    if(len(productos)== 0):
        print ("#aun no hay productos cargados. no se puede realizar la exportacion")
        return
    try: 
       with open ("productos.txt", "w") as archivo:
            for producto in productos:
                linea = producto["nombre"] + "," + str(producto["precio"]) + "," + producto["codigo"] + "\n"

                archivo.write(linea)
            print("productos exportados con exito.")
    except:
            print("error, no se pudo.")



     # funcion principal
def main(): 
    while True:
        menu() 

        opcion = input("ingrese una opcion:  ")

        if opcion == "1":
            cargar_producto()
        elif opcion =="2":
            listar_productos()
        elif opcion == "3":
            exportar_productos()
        elif opcion == "4":
            print("Gracias")
            break
        else:
            print("ingrese una opcion correcta")

main()