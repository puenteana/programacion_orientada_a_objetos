# Sistema básico de gestión de inventarios

class Producto:

    # Inicialización de los atributos
    def __init__(self, codigo, nombre, precio, stock):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    # Método para mostrar la información del producto
    def mostrar_informacion(self):
        print(f"Código: {self.codigo}")
        print(f"Producto: {self.nombre}")
        print(f"Precio unitario: ${self.precio:.2f}")
        print(f"Stock disponible: {self.stock} unidades")

    # Método para registrar una venta
    def vender(self, cantidad):
        if 0 < cantidad <= self.stock:
            self.stock -= cantidad
            print(f"Venta realizada: {cantidad} unidades de {self.nombre}")
        else:
            print("Cantidad inválida o stock insuficiente.")

    # Método para reponer mercadería
    def reponer(self, cantidad):
        if cantidad > 0:
            self.stock += cantidad
            print(f"Reposición realizada: {cantidad} unidades de {self.nombre}")
        else:
            print("La cantidad debe ser mayor que cero.")

    # Método para calcular el valor del inventario
    def calcular_valor_inventario(self):
        return self.precio * self.stock


# Creación de dos objetos de la clase Producto
producto1 = Producto("P001", "Computadora", 650, 10)
producto2 = Producto("P002", "Teclado", 25, 30)

# Presentación del inventario inicial
print("=== INVENTARIO INICIAL ===")
producto1.mostrar_informacion()
print()
producto2.mostrar_informacion()

# Registro de movimientos de inventario
print("\n=== MOVIMIENTOS DE INVENTARIO ===")
producto1.vender(3)
producto2.vender(5)
producto1.reponer(2)
producto2.reponer(10)

# Presentación del inventario actualizado
print("\n=== INVENTARIO ACTUALIZADO ===")
producto1.mostrar_informacion()
print()
producto2.mostrar_informacion()

# Cálculo del valor del inventario
valor1 = producto1.calcular_valor_inventario()
valor2 = producto2.calcular_valor_inventario()
valor_total = valor1 + valor2

print("\n=== VALORACIÓN DEL INVENTARIO ===")
print(f"Computadoras: ${valor1:.2f}")
print(f"Teclados: ${valor2:.2f}")
print(f"Valor total del inventario: ${valor_total:.2f}")
