class producto:
    def __init__ (self, precio, titulo, autor, editorial, año_de_edicion, preferencias):
        self.precio = precio
        self.titulo = titulo
        self.autor = autor
        self.editorial = editorial
        self.año_de_edicion = año_de_edicion
        self.preferencias = preferencias


    def vender (self):
        print(f"El producto {self.titulo} ha sido vendido por {self.precio}.")

    def comprar (self):
        print(f"Ha comprado el producto {self.titulo}.")

    def ver_catalogo (self):
        print(f"El catalogo incluye el producto {self.titulo} de {self.autor}, publicado por {self.editorial} en {self.año_de_edicion}.")

