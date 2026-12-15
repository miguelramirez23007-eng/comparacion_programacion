
# Clase Mascota
# Representa una mascota y sus caracteristicas

class Mascota:

    # Constructor de la clase
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Metodo para mostrar la informacion de la mascota
    def mostrar_informacion(self):
        print("\n===== INFORMACION DE LA MASCOTA =====")
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad, "años")
        print("====================================")

    # Metodo para representar el sonido de la mascota
    def hacer_sonido(self):
        if self.especie.lower() == "perro":
            print(self.nombre, "hace: ¡Guau guau!")
        elif self.especie.lower() == "gato":
            print(self.nombre, "hace: ¡Miau miau!")
        else:
            print(self.nombre, "hace un sonido de animal.")
