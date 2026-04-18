from seres_vivos.ser_vivo import SerVivo
from mamiferos.mamifero import Mamifero
from personas.persona import Persona

def demostrar_poo():
    print("=== Demostración de Programación Orientada a Objetos ===\n")

    # ser vivo
    print('###################Ser vivo#########')
    arbol = SerVivo("Apamate", 40, "Arbol", "Terrestre")
    arbol.mostrar_info()

    # mamifero
    print('###################Mamifero#########')
    perro = Mamifero("Firulais", 5, "Perro", "Doméstico", "Labrador", 3)
    perro.mostrar_info()
    

    # persona
    print('###################Persona#########')
    ada = Persona("Ada", 25, "Español", "Ingeniera")
    ada.mostrar_info()

if __name__ == "__main__":
    demostrar_poo()