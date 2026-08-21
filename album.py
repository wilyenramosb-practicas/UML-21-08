class Album:
    def __init__(self,titulo,anio):
        self.titulo = titulo
        self.anio = anio
        self.album = []

    def crear_album(self,cancion):
        self.album.append(cancion)
        print(f"se ha agregado la cancion al album")

    def mostrar_informacion(self):
        print(f"--INFORMACION--\n")
        print(f"--Nombre: {self.titulo}")
        print(f"--Genero: {self.anio}")
        if self.album:
            for cancion in self.album:
                print(f"{cancion.titulo}")

    