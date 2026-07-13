# main.py
# Punto de arranque del sistema de restaurante.
# Desde aquí se muestra el menú interactivo, se solicitan los datos
# al usuario, se crean los objetos y se llama a los métodos del
# servicio principal (Restaurante).

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def registrar_producto(restaurante):
    # Solicita los datos de un producto por consola y crea el objeto.
    print("\n--- Registrar producto ---")
    nombre = input("Nombre del producto: ")
    categoria = input("Categoría del producto: ")

    try:
        precio = float(input("Precio del producto: "))
    except ValueError:
        print("El precio ingresado no es válido.")
        return

    disponible_texto = input("¿Está disponible? (s/n): ").lower()
    disponible = disponible_texto == "s"

    try:
        nuevo_producto = Producto(nombre, categoria, precio, disponible)
        restaurante.registrar_producto(nuevo_producto)
    except ValueError as error:
        print(f"No se pudo registrar el producto: {error}")


def registrar_cliente(restaurante):
    # Solicita los datos de un cliente por consola y crea el objeto.
    print("\n--- Registrar cliente ---")
    nombre = input("Nombre del cliente: ")
    correo = input("Correo del cliente: ")

    try:
        id_cliente = int(input("ID del cliente: "))
    except ValueError:
        print("El ID ingresado no es válido.")
        return

    nuevo_cliente = Cliente(nombre, correo, id_cliente)
    restaurante.registrar_cliente(nuevo_cliente)


def buscar_producto(restaurante):
    print("\n--- Buscar producto ---")
    nombre_buscado = input("Ingrese el nombre del producto a buscar: ")
    producto_encontrado = restaurante.buscar_producto(nombre_buscado)

    if producto_encontrado:
        print("\nProducto encontrado:")
        producto_encontrado.mostrar_informacion()
    else:
        print("No se encontró ningún producto con ese nombre.")


def buscar_cliente(restaurante):
    print("\n--- Buscar cliente ---")
    try:
        id_buscado = int(input("Ingrese el ID del cliente a buscar: "))
    except ValueError:
        print("El ID ingresado no es válido.")
        return

    cliente_encontrado = restaurante.buscar_cliente(id_buscado)

    if cliente_encontrado:
        print("\nCliente encontrado:")
        cliente_encontrado.mostrar_informacion()
    else:
        print("No se encontró ningún cliente con ese ID.")


def mostrar_menu():
    print("\n========================================")
    print("        SISTEMA DE RESTAURANTE")
    print("========================================")
    print("1. Registrar producto")
    print("2. Listar productos")
    print("3. Buscar producto")
    print("----------------------------------------")
    print("4. Registrar cliente")
    print("5. Listar clientes")
    print("6. Buscar cliente")
    print("----------------------------------------")
    print("7. Salir")


def main():
    # Se crea una sola instancia del servicio Restaurante que
    # administrará las listas de productos y clientes durante
    # toda la ejecución del programa.
    restaurante = Restaurante()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_producto(restaurante)
        elif opcion == "2":
            restaurante.listar_productos()
        elif opcion == "3":
            buscar_producto(restaurante)
        elif opcion == "4":
            registrar_cliente(restaurante)
        elif opcion == "5":
            restaurante.listar_clientes()
        elif opcion == "6":
            buscar_cliente(restaurante)
        elif opcion == "7":
            print("Saliendo del sistema. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()
