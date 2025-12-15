from modelo_usuario import Usuario
from modelo_libro import Libro
from modelo_servidor import Servidor
from modelo_procesador import Procesador

def main():
    usuario = Usuario("Frank", "Ruiz", "010", "Calle 4", "frank", "1092532545")

    libro = Libro(
        5000, "Cien años de soledad", "Autor Gabriel", "Editorial No se",
        2024, "Drama", "Educativo"
    )

    servidor = Servidor()
    procesador = Procesador()

    
    

    usuario.comprar(libro)
    procesador.realizar_pago()
    servidor.muestra_pagina()
    procesador.mandar_datos_de_venta()


if __name__ == "__main__":
    main()
