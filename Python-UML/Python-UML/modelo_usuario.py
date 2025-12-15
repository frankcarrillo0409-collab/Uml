class Usuario:
    def __init__ (self, nombre, apellido, n_cuenta, direccion, login, password):
        self.nombre = nombre
        self.apellido = apellido
        self.n_cuenta = n_cuenta
        self.direccion = direccion
        self.login = login
        self.password = password

    def enviar_sugerencia (self):
        print(f"Sugerencia enviada por: {self.nombre} {self.apellido}")

    def leer (self):
        print(f"Esta leyendo la contraseña: {self.password}.")
    
    def comprar (self,producto): 
        print(f"El usuario {self.nombre} ha realizado una compra.")
        producto.comprar()

    def vender (self):
        print(f"Se ha realizado una venta para la direccion: {self.direccion}")

    def realizar_reclamacion (self): 
        print(f"Reclamacion realizada por el numero de cuenta: {self.n_cuenta}")

