class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def mostrar_info(self):
        print(f"Vehículo: {self.marca} {self.modelo}")


class Auto(Vehiculo):
    def __init__(self, marca, modelo, puertas):
        super().__init__(marca, modelo)
        self.puertas = puertas

    def mostrar_info(self):
        print(f"Auto: {self.marca} {self.modelo}, Puertas: {self.puertas}")


class Moto(Vehiculo):
    def __init__(self, marca, modelo, cilindrada):
        super().__init__(marca, modelo)
        self.cilindrada = cilindrada

    def mostrar_info(self):
        print(f"Moto: {self.marca} {self.modelo}, Cilindrada: {self.cilindrada}cc")



auto1 = Auto("Toyota", "Corolla", 4)
moto1 = Moto("Yamaha", "R15", 150)

auto1.mostrar_info()
moto1.mostrar_info()
