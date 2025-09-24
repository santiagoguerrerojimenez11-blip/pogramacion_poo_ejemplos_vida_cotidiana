class Cliente:
    def __init__(self, nombre, edad, rutina):
        self.nombre = nombre
        self.edad = edad
        self.rutina = rutina

    def mostrar_info(self):
        print(f"Cliente: {self.nombre}, Edad: {self.edad}, Rutina: {self.rutina}")



cliente1 = Cliente("Juan", 25, "Piernas")
cliente2 = Cliente("Ana", 30, "Pecho y espalda")

cliente1.mostrar_info()
cliente2.mostrar_info()
