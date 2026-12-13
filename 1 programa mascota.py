# Definimos la clase Mascota
 class Mascota:
     # Método constructor con 3 atributos
     def _init_(self, nombre, especie, edad):
         self.nombre = nombre
         self.especie = especie
         self.edad = edad
     # Método 1: Mostrar los datos de la mascota
     def mostrar_datos(self):
         return f"Nombre: {self.nombre}\nEspecie: {self.especie}\nEdad: {self.edad} años"
     # Método 2: Verificar si es una mascota adulta
     def es_adulto(self):
       if self.edad >= 2:
                 return f"{self.nombre} ya es una mascota adulta."
             else:
                 return f"{self.nombre} todavía es una mascota cachorra."
     # Creación de 2 objetos diferentes
     mascota1 = Mascota("Luna", "Perro", 3)
     mascota2 = Mascota("Mishi", "Gato", 1)
     # Mostramos la información
     print("=== Mascota 1 ===")
     print(mascota1.mostrar_datos())
     print(mascota1.es_adulto())
     print("\n=== Mascota 2 ===")
     print(mascota2.mostrar_datos())
     print(mascota2.es_adulto())   