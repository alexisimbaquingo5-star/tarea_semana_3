# Clase Mascota para gestionar informacion de mascotas

class Mascota:
    # Constructor con los atributos de la mascota
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Metodo para mostrar la informacion
    def mostrar_informacion(self):
        print("\n--- INFORMACION DE LA MASCOTA ---")
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad, "años")

    # Metodo para emitir un sonido
    def hacer_sonido(self):
        if self.especie.lower() == "perro":
            print(self.nombre, "dice: ¡Guau guau!")
        elif self.especie.lower() == "gato":
            print(self.nombre, "dice: ¡Miau!")
        else:
            print(self.nombre, "emite un sonido")