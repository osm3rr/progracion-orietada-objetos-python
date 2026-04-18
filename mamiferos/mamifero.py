from seres_vivos.ser_vivo import SerVivo

class Mamifero(SerVivo):
    def __init__(self, nombre, edad,\
                especie, habitat, tipo_pelo,\
                gestacion_meses):
        super().__init__(nombre, edad, especie, habitat)

        self.tipo_pelo = tipo_pelo
        self.gestacion_meses = gestacion_meses
        self.amantar = False

    def alimentarse(self):
        if self.amantar:
            print(f"{self.nombre} se está alimentando de leche materna.")
        else:
            print(f"{self.nombre} se está buscando comida.")

    def dar_a_luz(self):
        if self.vivo:
            print(f"{self.nombre} da a luz despues \
                  de {self.gestacion_meses} meses de gestación.")
        else:
            print(f"{self.nombre} no puede dar a luz\
                   porque no está vivo.")
            
    def mostrar_info(self):
        info_base = super().mostrar_info()
        return print(
                    f"{info_base}\n\
                    Tipo de pelo:{self.tipo_pelo}\n\
                    Meses de gestación:{self.gestacion_meses}"
                    )