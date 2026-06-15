# programacion_poo/main.py

# Importamos la clase Mascota desde el archivo mascota.py
from mascota import Mascota

def iniciar_programa():
    print("=======================================")
    print("    SISTEMA GESTIÓN DE MASCOTAS (POO)  ")
    print("=======================================\n")

    # 1. Crear al menos dos objetos de la clase Mascota (Instanciación)
    mascota_uno = Mascota("Firulais", "Perro", 5)
    mascota_dos = Mascota("Michi", "Gato", 3)

    # 2. Ejecutar los métodos definidos para el primer objeto
    print("--- Datos del Primer Objeto ---")
    mascota_uno.mostrar_informacion()
    mascota_uno.hacer_sonido()
    print("-" * 50)

    # 3. Ejecutar los métodos definidos para el segundo objeto
    print("--- Datos del Segundo Objeto ---")
    mascota_dos.mostrar_informacion()
    mascota_dos.hacer_sonido()
    print("=======================================")

# Bloque principal de ejecución del archivo main
if __name__ == "__main__":
    iniciar_programa()