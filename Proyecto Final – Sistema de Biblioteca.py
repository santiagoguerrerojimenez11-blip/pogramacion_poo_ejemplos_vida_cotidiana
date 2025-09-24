class Material:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.__disponible = True

    def prestar(self):
        if self.__disponible:
            self.__disponible = False
            print(f"'{self.titulo}' ha sido prestado.")
        else:
            print(f"'{self.titulo}' no está disponible.")

    def devolver(self):
        self.__disponible = True
        print(f"'{self.titulo}' ha sido devuelto.")

    def mostrar_info(self):
        pass


class Libro(Material):
    def __init__(self, titulo, autor, paginas):
        super().__init__(titulo, autor)
        self.paginas = paginas

    def mostrar_info(self):
        print(f"Libro: {self.titulo}, Autor: {self.autor}, Páginas: {self.paginas}")


class Revista(Material):
    def __init__(self, titulo, autor, edicion):
        super().__init__(titulo, autor)
        self.edicion = edicion

    def mostrar_info(self):
        print(f"Revista: {self.titulo}, Autor: {self.autor}, Edición: {self.edicion}")



libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 471)
revista1 = Revista("National Geographic", "Varios", "Septiembre 2023")

libro1.mostrar_info()
revista1.mostrar_info()

libro1.prestar()
libro1.devolver()
