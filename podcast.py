from contenido import Contenido

class Podcast(Contenido):
    def __init__(self, titulo, duracion, categoria, numero_episodio):
        super().__init__(titulo, duracion)
        self.categoria = categoria
        self.numero_episodio = numero_episodio

    def reproducir(self):
        return super().reproducir()

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"--Categoria: {self.categoria}")
        print(f"--Numero de episodio: {self.numero_episodio}")