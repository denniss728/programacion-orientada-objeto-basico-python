#YUNIOR DENNIS 

class Animal:
    #Atributos = Variables 
    #Construtor
    #Metodos
    nombre = None
    edad = None
    especie = None
    color = None

    #constructor
    def __init__(self, nombre, edad, especie, color):
        self.nombre = nombre
        self.edad = edad
        self.especie = especie
        self.color = color

    #Crear Métodos 
    def comer(self):
        print("Estoy comiendo")

    def hacer_sonido(self):
        print("Estoy haciendo un sonido")

    def dormir(self):
        print("Estoy durmiendo😴😴😴")

