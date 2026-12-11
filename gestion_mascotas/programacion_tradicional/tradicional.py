
# Sistema de gestión de mascotas
# Programación tradicional

# Función para registrar una mascota
def registrar_mascota():
    print("=== REGISTRO DE MASCOTA ===")

    nombre = input("Ingrese el nombre: ")
    especie = input("Ingrese la especie: ")
    edad = int(input("Ingrese la edad: "))

    return nombre, especie, edad


# Función para mostrar la información
def mostrar_informacion(nombre, especie, edad):
    print("\n=== INFORMACIÓN DE LA MASCOTA ===")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad} años")


# Ejecución del programa
nombre, especie, edad = registrar_mascota()

mostrar_informacion(nombre, especie, edad)
