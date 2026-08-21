from contenido import Contenido

class Cancion(Contenido):
    def __init__(self, titulo, duracion, genero):
        super().__init__(titulo, duracion)
        self.genero = genero

    def reproducir(self):
        return super().reproducir()
    
    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"--Genero: {self.genero}")
    