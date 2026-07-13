# Sistema de Restaurante - Programación Orientada a Objetos

**Estudiante:** Daniela Dayana Jiménez Zapata
**Asignatura:** Programación Orientada a Objetos
**Semana:** 7
**Universidad:** Universidad Estatal Amazónica (UEA)

## Descripción del sistema

Este proyecto es una versión mejorada del sistema `restaurante_app`, desarrollada en Python
aplicando Programación Orientada a Objetos. El sistema permite registrar, listar y buscar
productos y clientes de un restaurante mediante un menú interactivo ejecutado desde consola.
A diferencia de versiones anteriores, los objetos ya no se encuentran quemados directamente
en el código, sino que se crean a partir de los datos ingresados por el usuario mediante `input()`.

## Estructura del proyecto

```
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
└── main.py
```

- **modelos/producto.py:** contiene la clase `Producto`, encargada de representar un producto
  del restaurante (nombre, categoría, precio y disponibilidad).
- **modelos/cliente.py:** contiene la clase `Cliente`, encargada de representar un cliente
  registrado en el sistema (nombre, correo e ID).
- **servicios/restaurante.py:** contiene la clase `Restaurante`, encargada de administrar las
  listas de productos y clientes, junto con los métodos para registrar, listar y buscar registros.
- **main.py:** punto de arranque del programa. Muestra el menú interactivo, solicita los datos
  al usuario, crea los objetos correspondientes y llama a los métodos del servicio principal.

## Uso del constructor en la clase Producto

La clase `Producto` utiliza un constructor tradicional `__init__()` que recibe el nombre,
la categoría, el precio y la disponibilidad del producto, y los asigna mediante los setters
de la clase para que las validaciones se apliquen desde el momento de la creación del objeto.

## Uso de @property y @setter

Los atributos `nombre`, `categoria`, `precio` y `disponible` de la clase `Producto` están
controlados mediante `@property` y `@setter`. Esto permite validar que el nombre y la categoría
no estén vacíos, y que el precio sea siempre mayor que cero, evitando que se asignen datos
inválidos al objeto.

## Uso de @dataclass en la clase Cliente

La clase `Cliente` se implementó utilizando el decorador `@dataclass`, el cual genera de forma
automática el constructor y otros métodos básicos a partir de los atributos declarados (`nombre`,
`correo` e `id_cliente`), simplificando la creación de esta clase.

## Descripción del menú interactivo

El archivo `main.py` presenta un menú con las siguientes opciones:

```
========================================
        SISTEMA DE RESTAURANTE
========================================
1. Registrar producto
2. Listar productos
3. Buscar producto
----------------------------------------
4. Registrar cliente
5. Listar clientes
6. Buscar cliente
----------------------------------------
7. Salir
```

El sistema se mantiene en ejecución mediante un bucle hasta que el usuario selecciona la
opción de salir. Cada opción llama a una función específica que solicita los datos necesarios,
crea el objeto correspondiente (Producto o Cliente) y lo registra en la clase de servicio
`Restaurante`.

## Reflexión

Crear objetos a partir de datos ingresados por el usuario, en lugar de dejarlos quemados
directamente en el código, permite que el sistema sea realmente funcional y dinámico. De esta
manera, el programa puede adaptarse a información real y cambiante, tal como ocurriría en un
restaurante en funcionamiento, donde los productos y clientes se van registrando con el tiempo
y no se conocen de antemano al momento de escribir el código.
