from mamiferos.mamifero import Mamifero

class Persona(Mamifero):
    def __init__(self, nombre, edad, idioma, ocupacion,\
                  especie='humano',\
                  habitat='terrestre',\
                 tipo_pelo='Piel', gestacion_meses=9):
        super().__init__(nombre, edad, especie, habitat,\
                         tipo_pelo, gestacion_meses)
        self.idioma = idioma
        self.ocupacion = ocupacion

    # comportamientos especificos de personas
    def alimentarse(self):
        return print(f"{self.nombre} se está alimentando \
                     con comida preparada.")
    
    def comunicarse(self):
        return print(f"{self.nombre} se comunica en \
                     {self.idioma}")
    
    def trabajar(self):
        return print(f"{self.nombre} trabaja como:\
                     {self.ocupacion}")
    def mostrar_info(self):
        info_base = super().mostrar_info()
        return print(f"\
                     {info_base}\
                     Idioma: {self.idioma}\
                     Ocupacion: {self.ocupacion}\
                     ")

