from modelo_producto import producto
class revista(producto):
    def __init__ (self, precio, titulo, autor, editorial, año_de_edicion, preferencias, categoria):
        super().__init__(precio, titulo, autor, editorial, año_de_edicion, preferencias)
        self.categoria = categoria

        
        
