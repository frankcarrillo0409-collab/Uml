from modelo_producto import producto
class articulo_online(producto):
    def __init__ (self, precio, titulo, autor, editorial, año_de_edicion, preferencias, tema):
        super().__init__(precio, titulo, autor, editorial, año_de_edicion, preferencias)
        self.tema = tema

        def publicar (self):
            print(f"El titulo del articulo es: {self.titulo}")
        
