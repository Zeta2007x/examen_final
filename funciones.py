    #print("1. Stock por editorial")
    #print("2. Buscar libros por precio")
    #print("3. Actualizar precio de libro")
    #print("4. Salir")





catalogo = {
'BK001': ['El Quijote', 'Miguel de Cervantes', 'físico', 1200, 'Editorial Planeta', 'español'],
'BK002': ['1984', 'George Orwell', 'digital', 328, 'Penguin', 'inglés'],
'BK003': ['Rayuela', 'Julio Cortázar', 'físico', 600, 'Sudamericana', 'español'],
'BK004': ['Sapiens', 'Yuval Noah Harari', 'digital', 450, 'Debate', 'inglés'],
}

inventario = {
'BK001': [15990, 3],
'BK002': [8990, 0],
'BK003': [18990, 7],
'BK004': [12500, 5],
}



def stock_editorial(editorial):
    editorial = input("ingrese nombre de la editorial que desea buscar")
    for editorial in catalogo:
        if editorial in catalogo:
            print(inventario["BK004"])




def buscar_por_precio(precio1):
    precio1 = int(input("ingrese el precio que desea buscar: "))
    for precio1 in inventario:
        if precio1 == inventario[0]:
            precio1()
    
        
    

