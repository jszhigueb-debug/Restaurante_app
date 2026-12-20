
class Restaurante:
    # Constructor de la clase
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    # Agregar un producto al restaurante
    def agregar_producto(self, producto):
        self.productos.append(producto)

    # Registrar un cliente
    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)

    # Mostrar todos los productos
    def mostrar_productos(self):
        print("\n--- PRODUCTOS DEL RESTAURANTE ---")
        for producto in self.productos:
            print(producto)

    # Mostrar todos los clientes
    def mostrar_clientes(self):
        print("\n--- CLIENTES REGISTRADOS ---")
        for cliente in self.clientes:
            print(cliente)

    # Mostrar el nombre del restaurante
    def __str__(self):
        return f"Restaurante: {self.nombre}"
