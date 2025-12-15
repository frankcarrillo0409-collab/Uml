from modelo_producto import producto
class articulo(producto):
    def __init__ (self, precio, titulo, autor, editorial, año_de_edicion, preferencias, clasificacion, tema, vendedor):
        super().__init__(precio, titulo, autor, editorial, año_de_edicion, preferencias)
        self.clasificacion = clasificacion
        self.tema = tema
        self.vendedor = vendedor

