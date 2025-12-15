from modelo_producto import producto
class novedades(producto):
    def __init__ (self, precio, titulo, autor, editorial, año_de_edicion, preferencias, clasificacion, tema):
        super().__init__(precio, titulo, autor, editorial, año_de_edicion, preferencias)
        self.clasificacion = clasificacion
        self.tema = tema

        def cambiar_clasificacion (self):
            print(f"La nueva clasificación es: {self.clasificacion}")
            return "Clasificación cambiada."

