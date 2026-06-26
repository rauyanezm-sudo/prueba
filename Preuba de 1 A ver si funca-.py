def mostrar_menu():
    print("n\==========MENÚ PRINCIPAL===========")
    print("1. Agregar producto")
    print("2. Buscar producto")
    print("3. Eliminar producto")
    print("4. Actualizar disponibilidad")
    print("5. Mostrar productos")
    print("6. Salir")
    print("n\=====================================")


def leer_opcion_menu():
    while True:
        opcion = input("Elija una opción: ")
        if opcion.isdigit():
            opcion_num = int(opcion)
            if 1 <= opcion_num <= 6:
                return opcion_num
        print("Opción inválida. Ingrese un número entre 1 y 6.")