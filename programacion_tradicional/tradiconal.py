
# Sistema de gestion de mascotas
# Programa realizado con Programacion Tradicional

# Funcion para registrar los datos de una mascota
def registrar_mascota():
    print("\n--- REGISTRO DE MASCOTA ---")

    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")

    edad = int(input("Ingrese la edad de la mascota: "))

    return nombre, especie, edad


# Funcion para mostrar la informacion registrada
def mostrar_informacion(nombre, especie, edad):
    print("\n===== INFORMACION DE LA MASCOTA =====")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad, "años")
    print("====================================")


# Programa principal
print("SISTEMA DE GESTION DE MASCOTAS")

# Se registran los datos utilizando la funcion
nombre, especie, edad = registrar_mascota()

# Se muestra la informacion utilizando otra funcion
mostrar_informacion(nombre, especie, edad)
