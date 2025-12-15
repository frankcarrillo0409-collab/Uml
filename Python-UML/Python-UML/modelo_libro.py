from modelo_producto import producto
class Libro(producto):
    def __init__ (self, precio, titulo, autor, editorial, año_de_edicion, preferencias, genero):
        super().__init__(precio, titulo, autor, editorial, año_de_edicion, preferencias)
        self.genero = genero



