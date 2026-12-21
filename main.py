# Programa principal para gestionar mascotas
# Importamos la clase Mascota desde el archivo mascota.py

from mascota import Mascota

# Crear dos objetos de la clase Mascota
mascota1 = Mascota("Max", "Perro", 3)
mascota2 = Mascota("Michi", "Gato", 2)

# Mostrar informacion de cada mascota
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

mascota2.mostrar_informacion()
mascota2.hacer_sonido()