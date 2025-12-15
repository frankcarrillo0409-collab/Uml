from modelo_hilo import Hilo

class Recolector(Hilo):
    def envia_novedades(self):
        hilo = Hilo()
        hilo.busca_novedades()
        print("Novedades enviadas")
