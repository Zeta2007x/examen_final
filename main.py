import funciones as fn



while True:
    print("1. Stock por editorial")
    print("2. Buscar libros por precio")
    print("3. Actualizar precio de libro")
    print("4. Salir")


    try:
        opc = int(input("ingrese a la opcion que desea ingresar 1-4: "))
    except ValueError:
        print("ERROR ingrese una opcion valida porfavor")
    if opc >= 5 or  opc <= 0:
        print("debe seleccionar una opcion del menu")

    if opc == 1:
        fn.stock_editorial(catalogo,editorial)
    elif opc == 2:
        fn.buscar_por_precio(inventario,precio)
    elif opc == 3:
        fn.actualizar_precio(inventario,nuevo_precio,codigo)
    elif opc == 4:
        print("saliendo del sistema...")
        break
