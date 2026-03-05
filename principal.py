#YUNIOR DENNIS 

from perro import Perro
from gato import Gato

def principal():
    print("=======================================")
    print("Yunior dennis")
    print("PROGRAMACION ORIENTADA A OBJETOS")
    print("=======================================")
    perrito = Perro("Firulais",2, "pitbull", "negro")
    print(perrito.nombre)
    print(perrito.edad)
    print(perrito.especie)
    print(perrito.color)
    
    print("===================================================")

    perrito2 = Perro("Tarzán",7, "chihuahua", "Marrón")
    print(perrito2.nombre)
    print(perrito2.edad)
    print(perrito2.especie)
    print(perrito2.color)
    perrito2.comer()

    perrito2.dormir()
    print("===================================================")
    gatito = Gato("Michi", 3, "Angora", "blanco", 3)
    gatito.maullar()
    gatito.set_cantidad_patas(4)
    gatito.mostrar_cantidad_patas()

principal()
