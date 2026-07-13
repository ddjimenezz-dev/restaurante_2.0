# modelos/cliente.py
# Clase Cliente: representa un cliente registrado en el restaurante.
# Se implementa utilizando el decorador @dataclass, que genera de
# forma automática el constructor y otros métodos básicos.

from dataclasses import dataclass


@dataclass
class Cliente:
    nombre: str
    correo: str
    id_cliente: int

    def mostrar_informacion(self):
        # Muestra la información del cliente de forma legible.
        print(f"ID: {self.id_cliente}")
        print(f"Nombre: {self.nombre}")
        print(f"Correo: {self.correo}")
