# programacion_tradicional/tradicional.py

def registrar_mascota():
    """
    Función para registrar la información de la mascota.
    Solicita los datos obligatorios mediante teclado.
    """
    print("=======================================")
    print("      REGISTRO DE NUEVA MASCOTA        ")
    print("=======================================")
    
    # Solicitud de datos mediante teclado utilizando input()
    nombre = input("-> Ingrese el NOMBRE de la mascota: ").strip()
    especie = input("-> Ingrese la ESPECIE de la mascota: ").strip()
    edad = input("-> Ingrese la EDAD de la mascota: ").strip()
    
    # Retornamos las variables organizadas en una estructura básica (diccionario)
    return {
        "nombre": nombre,
        "especie": especie,
        "edad": edad
    }

def mostrar_mascota(mascota_datos):
    """
    Función para mostrar la información registrada
    de forma limpia, clara y organizada.
    """
    print("\n=======================================")
    print("   INFORMACIÓN REGISTRADA DE LA MASCOTA ")
    print("=======================================")
    print(f"🐾 Nombre  : {mascota_datos['nombre']}")
    print(f"🧬 Especie : {mascota_datos['especie']}")
    print(f"🎂 Edad    : {mascota_datos['edad']} años")
    print("=======================================")

# Bloque principal que controla la ejecución del programa tradicional
if __name__ == "__main__":
    # 1. Llamamos a la función para capturar datos por teclado
    datos_capturados = registrar_mascota()
    
    # 2. Pasamos los datos a la función encargada de imprimirlos de forma organizada
    mostrar_mascota(datos_capturados)