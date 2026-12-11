
# Clase que representa una mascota
class Mascota:

    # Inicialización de los atributos
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Método para mostrar la información
    def mostrar_informacion(self):
        print("\n=== INFORMACIÓN DE LA MASCOTA ===")
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} años")

    # Método para emitir un sonido según la especie
    def hacer_sonido(self):
        if self.especie.lower() == "perro":
            print("Sonido: Guau guau")
        elif self.especie.lower() == "gato":
            print("Sonido: Miau miau")
        else:
            print("Sonido: No definido")
