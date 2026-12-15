
# Programa principal del sistema de mascotas
# Utiliza Programacion Orientada a Objetos

# Importamos la clase Mascota
from mascota import Mascota

print("SISTEMA DE GESTION DE MASCOTAS CON POO")

# Registro de la primera mascota
print("\n--- PRIMERA MASCOTA ---")
nombre1 = input("Ingrese el nombre: ")
especie1 = input("Ingrese la especie: ")
edad1 = int(input("Ingrese la edad: "))

# Registro de la segunda mascota
print("\n--- SEGUNDA MASCOTA ---")
nombre2 = input("Ingrese el nombre: ")
especie2 = input("Ingrese la especie: ")
edad2 = int(input("Ingrese la edad: "))

# Creacion de dos objetos de la clase Mascota
mascota1 = Mascota(nombre1, especie1, edad1)
mascota2 = Mascota(nombre2, especie2, edad2)

# Mostramos la informacion de cada objeto
print("\n--- DATOS REGISTRADOS ---")

mascota1.mostrar_informacion()
mascota1.hacer_sonido()

mascota2.mostrar_informacion()
mascota2.hacer_sonido()
