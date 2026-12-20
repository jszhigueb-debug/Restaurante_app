
# Importar las clases de los diferentes módulos
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Crear el restaurante
restaurante = Restaurante("Delicias Amazónicas")

# Crear productos
producto1 = Producto("Encebollado", 3.50, "Comida")
producto2 = Producto("Seco de pollo", 4.00, "Comida")
producto3 = Producto("Jugo de naranja", 1.50, "Bebida")

# Crear clientes
cliente1 = Cliente("Carlos Pérez", "2100000001", "0991234567")
cliente2 = Cliente("María López", "2100000002", "0987654321")

# Agregar productos al restaurante
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)

# Registrar clientes
restaurante.registrar_cliente(cliente1)
restaurante.registrar_cliente(cliente2)

# Mostrar la información del restaurante
print(restaurante)

# Mostrar productos y clientes registrados
restaurante.mostrar_productos()
restaurante.mostrar_clientes()
