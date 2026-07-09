def menu():
    print("========= MENÚ PRINCIPAL ========")
    print("1.Unidades por categoria")
    print("2.Busqueda de productos por rango de precio")
    print("3.Actualizar precio del producto")
    print("4.Agregar producto")
    print("5.Eliminar producto")
    print("6.Salir")
    print("==================================")

def leer_opc():
    try:
        opc = int(input("Ingrese una opcion(1/6)\n"))
        if opc >=1 or opc <=6:
            return opc 
        raise ValueError
    except ValueError:
        print("Opcion ingresada no valida")















def validar_codigo(codigo):
    return codigo.strip() == ""

def validar_nombre(nombre):
    return nombre.strip() == ""

def validar_categoria(categoria):
    return categoria.strip() == ""

def validar_marca(marca):
    return marca.strip() == ""

def validar_peso(peso):
    return peso < 0

def validar_importado(importado):
    return importado.lower() == "s" or importado.lower() == "n"

def validar_paracachorro(cachorro):
    return cachorro.lower() == "s" or cachorro.lower() == "n"

def validar_precio(precio):
    return precio < 0

def validar_unidades(unidades):
    return  unidades >= 0 


def agregar_producto(productos, stock):

    codigo = input("Ingrese el codigo del procucto:\n")

    if  validar_codigo(codigo):
        print("Codigo ingresado no valido")
        return

    nombre = input("Ingrese el nombre del producto:\n")

    if  validar_nombre(nombre):
        print("Nombre ingresado no valido")
        return
    
    categoria = input("Ingrese la categoria del producto:\n")

    if validar_categoria(categoria):
        print("Categoria ingresada no valida")
        return
    
    marca = input("Ingresa la marca del producto:\n")

    if validar_marca(marca):
        print("Marca ingresada no valida")
        return
    
    try:
        peso = float(input("Ingrese el peso del producto:\n"))
    except ValueError:
        print("Peso ingresado no valido")
        return
    
    if validar_peso(peso):
        print("Peso ingresado no valido")
        return
    
    es_importado = input("Es importado?(s/n)")

    if not validar_importado(es_importado):
        print("Opcion ingresada no valida")
        return
    
    es_para_cachorro = input("Es para cachorro(s/n)")

    if not validar_paracachorro(es_para_cachorro):
        print("Opcion ingresada no valida")
        return
    
    try:
        precio = int(input("Ingrese el precio del producto"))
    except ValueError:

        print("Precio ingresado no valido")
        return
    
    if validar_precio(precio):
        precio("Precio ingresado no valido")
        return
    
    try:
        unidades = int(input("Ingrese la cantidad de unidades"))
    except ValueError:
        print("Unidades ingresada no validas")
        return
    
    if not validar_unidades(unidades):
        print("Unidades ingresada no validas")
        return
    
    if es_para_cachorro.lower() == "s":
        es_para_cachorro = True
    else:
        es_para_cachorro = False

    if es_importado.lower() == "s":
        es_importado = True
    else:
        es_importado = False

    

    productos[codigo] = [nombre,categoria,marca,peso,es_importado,es_para_cachorro]
    stock[codigo] = [precio,unidades]
    

def unidades_categoria(categoria,productos,stock):
    unidades = 0
    codigo = []
    for clave, valor in productos.items():
        if valor[1] == categoria:
            codigo.append(clave)
        else:
            print("El producto ingresado no se encontro")
    for clave, valor in stock.items():
        if clave in codigo:
            unidades += valor[1]

    print(f"el total de las unidades disponibles es de {unidades}")

    
def busqueda_precio(p_min, p_max, stock, productos):
    
    print("Los productos encontrados son:")
    for clave, valor in stock.items():
        if valor[0] >= p_min and valor[0] <= p_max:
            nombre = productos[clave][0]
            precio = valor[0]
            print(nombre, precio)

def eliminar_producto(codigo, stock, productos):
    
    if buscar_codigio(codigo,productos):
        for clave in productos.keys():
            if clave == codigo:
                productos.pop(codigo)
                stock.pop(codigo)
                print("Se ha borrado exitosamente!")
                return

def buscar_codigio(codigo,productos):
    for clave in productos.keys():
        if clave == codigo:
            return True
    return False
    
def actualizar_precio(codigo, nuevo_precio, productos, stock):
    if buscar_codigio(codigo,productos):
        stock[codigo][0] = nuevo_precio
    else:
        print("Codigo no econtrado")




productos = {}
stock = {}
while True:
    menu()
    opc = leer_opc()

    if opc == 1:
        if len(productos) == 0:
            print("Aun no se han ingresado productos")
        else:
            categoria = input("Ingrese la categoria que esta buscando")
            unidades_categoria(categoria,productos, stock)
    elif opc == 2:
        if len(productos) == 0:
            print("Aun no se han ingresado productos")
        else:
            try:
                p_min = int(input("Ingrese precio minimo"))
                if p_min < 0:
                    raise ValueError
            except ValueError:
                print("Valor ingresado no valido")

            try:
                p_max = int(input("Ingrese precio maximo"))
                if p_max < 0:
                    raise ValueError
                if p_max < p_min:
                    raise ValueError
            except ValueError:
                print("Valor ingresado no valido")

            busqueda_precio(p_min,p_max,stock,productos)

    elif opc == 3:
        if len(productos) == 0:
            print("Aun no se han ingresado productos")
        
        else:
            while True:
                codigo = input("Ingrese el codigo del producto que desea actualizar")
                try:
                    nuevo_precio = int(input("Ingrese el nuevo precio que desea ingresar"))
                    if nuevo_precio < 0:
                        raise ValueError
                except ValueError:
                    print("Valor ingresado no valido")

                actualizar_precio(codigo,nuevo_precio,productos,stock)
                
                respuesta = input("Desea seguir atualizado otro precio?(s/n)")
                
                if respuesta == "s":
                    continue
                elif respuesta == "n":
                    break
                else:
                    print("Respuesta ingresada no valida")



    elif opc == 4:
        agregar_producto(productos,stock)
    elif opc == 5:
        if len(productos) == 0:
            print("Aun no se han ingresado productos")
        else:
            codigo = input("Ingrese el codigo del producto que desea eliminar")
            eliminar_producto(codigo,stock,productos)
    elif opc == 6:
        print("Programa finalizado")
        break

