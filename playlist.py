class Playlist:
    def __init__(self,nombre, descripcion):
        self.nombre = nombre
        self.descripcion = descripcion
        self.canciones = []

    def agrega_cancion(self, cancion):
        self.canciones.append(cancion)

    def eliminar_cancion(self,cancion):
        for music in self.canciones:
            if music.titulo == cancion:
                self.canciones.remove(music)
            else:
                print("no se encuentra dentro de la lista")

    def mostrar_playlist(self):
        print(f"""
        ----PLAYLIST----
        Nombre: {self.nombre}
        Descripciom: {self.descripcion}""")
        
        for cancion in self.canciones:
            print(f"""
            ----------Canciones----------------------
            Titulo: {cancion.titulo} / Duracion: {cancion.duracion}""")
