# clase de Producto
class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio


# Clase Carrito
class Carrito:
    def __init__(self):
        self.total = 0   # total de dinero

    def agregar(self, producto):
        # sumamos el precio del producto al total
        self.total += producto.precio
        print(f"Agregado: {producto.nombre}")

    def mostrar_total(self):
        print(f"Total a pagar: ${self.total}")


# Crear productos
p1 = Producto ("Pan", 1)
p2 = Producto("Leche", 2)

# Crear carrito
carrito = Carrito()

# Agregar productos
carrito.agregar(p1)
carrito.agregar(p2)

# Mostrar total
carrito.mostrar_total()
