

class Artista:
    def __init__(self,nombre,genero):
        self.nombre = nombre
        self.genero = genero
        self.canciones = []

    def crear_cancion(self,cancion):
        self.canciones.append(cancion)
        print(f"{self.nombre} ha creado la cancion")

    def mostrar_informacion(self):
        print(f"--INFORMACION--\n")
        print(f"--Nombre: {self.nombre}")
        print(f"--Genero: {self.genero}")
        if self.canciones:
            for cancion in self.canciones:
                print(f"{cancion.titulo}")