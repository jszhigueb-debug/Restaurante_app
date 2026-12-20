# Sistema de Gestión de Restaurante

**Estudiante:** Jeremy Smith Zhigue Betancourt

**Asignatura:** Programación Orientada a Objetos

**Semana:** 4 - Bloque II

## 1. Descripción del proyecto

Este proyecto consiste en desarrollar un sistema básico de gestión de restaurante utilizando Python y los principios de la Programación Orientada a Objetos (POO).

El programa permite registrar productos, almacenar información de clientes y administrar estos datos mediante una clase principal llamada Restaurante.

## 2. Estructura del proyecto

```text
restaurante_app/
├── modelos/
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   └── restaurante.py
└── main.py
```

## 3. Descripción de los módulos

- **producto.py:** contiene la clase Producto, que almacena el nombre, precio y categoría de los productos.
- **cliente.py:** contiene la clase Cliente, que almacena el nombre, identificación y teléfono.
- **restaurante.py:** contiene la clase Restaurante, encargada de administrar los productos y clientes registrados.
- **main.py:** es el archivo principal donde se importan las clases, se crean los objetos y se ejecuta el programa.

## 4. Conceptos de POO aplicados

En este proyecto se utilizaron clases, objetos, atributos, constructores `__init__()`, métodos y el método especial `__str__()`. También se aplicaron importaciones para comunicar los diferentes módulos del sistema.

## 5. Reflexión

La modularización del software es importante porque permite organizar mejor el código y separar las responsabilidades de cada clase. Esto facilita la comprensión, el mantenimiento y la modificación del programa. Además, permite trabajar de manera ordenada y reutilizar el código en futuros proyectos.
