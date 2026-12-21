# Sistema de gestion de mascotas usando programacion tradicional

# Funcion para registrar una mascota
def registrar_mascota():
    print("REGISTRO DE MASCOTA")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = int(input("Ingrese la edad de la mascota: "))

    return nombre, especie, edad


# Funcion para mostrar la informacion de la mascota
def mostrar_mascota(nombre, especie, edad):
    print("\n--- INFORMACION DE LA MASCOTA ---")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad, "años")


# Programa principal
mascota1 = registrar_mascota()
mostrar_mascota(mascota1[0], mascota1[1], mascota1[2])

mascota2 = registrar_mascota()
mostrar_mascota(mascota2[0], mascota2[1], mascota2[2])