# servicios/restaurante.py
# Clase Restaurante: clase de servicio encargada de administrar
# las listas de productos y clientes registrados en el sistema.


class Restaurante:

    def __init__(self):
        self.productos = []
        self.clientes = []

    # ---------- Métodos para productos ----------
    def registrar_producto(self, producto):
        self.productos.append(producto)
        print(f"Producto '{producto.nombre}' registrado correctamente.")

    def listar_productos(self):
        if not self.productos:
            print("No hay productos registrados todavía.")
            return
        print("\n--- Lista de productos ---")
        for producto in self.productos:
            producto.mostrar_informacion()
            print("-" * 30)

    def buscar_producto(self, nombre_buscado):
        for producto in self.productos:
            if producto.nombre.lower() == nombre_buscado.lower():
                return producto
        return None

    # ---------- Métodos para clientes ----------
    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)
        print(f"Cliente '{cliente.nombre}' registrado correctamente.")

    def listar_clientes(self):
        if not self.clientes:
            print("No hay clientes registrados todavía.")
            return
        print("\n--- Lista de clientes ---")
        for cliente in self.clientes:
            cliente.mostrar_informacion()
            print("-" * 30)

    def buscar_cliente(self, id_buscado):
        for cliente in self.clientes:
            if cliente.id_cliente == id_buscado:
                return cliente
        return None
