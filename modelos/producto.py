# modelos/producto.py
# Clase Producto: representa un producto disponible en el restaurante.
# Se implementa con constructor tradicional __init__ y se controlan
# sus atributos principales mediante @property y @setter.


class Producto:

    def __init__(self, nombre, categoria, precio, disponible=True):
        # Se usan los setters para que las validaciones se apliquen
        # también en el momento de la creación del objeto.
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible

    # ---------- Propiedad: nombre ----------
    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, nuevo_nombre):
        if not nuevo_nombre or nuevo_nombre.strip() == "":
            raise ValueError("El nombre del producto no puede estar vacío")
        self._nombre = nuevo_nombre.strip()

    # ---------- Propiedad: categoria ----------
    @property
    def categoria(self):
        return self._categoria

    @categoria.setter
    def categoria(self, nueva_categoria):
        if not nueva_categoria or nueva_categoria.strip() == "":
            raise ValueError("La categoría del producto no puede estar vacía")
        self._categoria = nueva_categoria.strip()

    # ---------- Propiedad: precio ----------
    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, nuevo_precio):
        if nuevo_precio <= 0:
            raise ValueError("El precio del producto debe ser mayor que cero")
        self._precio = nuevo_precio

    # ---------- Propiedad: disponible ----------
    @property
    def disponible(self):
        return self._disponible

    @disponible.setter
    def disponible(self, nuevo_estado):
        self._disponible = nuevo_estado

    def mostrar_informacion(self):
        # Muestra la información del producto de forma legible.
        estado = "Disponible" if self.disponible else "No disponible"
        print(f"Nombre: {self.nombre}")
        print(f"Categoría: {self.categoria}")
        print(f"Precio: ${self.precio:.2f}")
        print(f"Estado: {estado}")
