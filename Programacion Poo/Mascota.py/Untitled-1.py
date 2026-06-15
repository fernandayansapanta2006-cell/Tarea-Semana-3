# programacion_poo/mascota.py

class Mascota:
    """
    Clase Mascota que define la estructura (atributos) y el 
    comportamiento (métodos) de los objetos del sistema.
    """
    
    # Método Constructor: Inicializa los atributos obligatorios de la mascota
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre      # Atributo público
        self.especie = especie    # Atributo público
        self.edad = edad          # Atributo público

    # Método solicitado: Muestra la información del objeto de forma organizada
    def mostrar_informacion(self):
        print(f"🐾 Nombre: {self.nombre:<12} | 🧬 Especie: {self.especie:<8} |  Edad: {self.edad} años")

    # Método solicitado: Emite un sonido de acuerdo a la especie de la mascota
    def hacer_sonido(self):
        especie_baja = self.especie.lower()
        
        if especie_baja == "perro":
            print(f"    {self.nombre} dice: ¡Guau! ")
        elif especie_baja == "gato":
            print(f"   {self.nombre} dice: ¡Miau! ")
        else:
            print(f"    {self.nombre} hace un sonido característico. ✨")