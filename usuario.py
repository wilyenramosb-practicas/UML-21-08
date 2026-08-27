from playlist import Playlist
class Usuario:
    def __init__(self,nombre, correo, premium):
        self.nombre = nombre
        self.correo = correo
        self.premium = premium
        self.playlist = []

    def crear_playlist(self, nombre, descripcion):
        etiqueta = Playlist(nombre,descripcion)
        return etiqueta

    def guardar_playlist(self, playlist):
        self.playlist.append(playlist)

    def mostrar_informacion(self):
        print(f"""
        ----INFORMACION-----
        Nombre: {self.nombre}
        Correo: {self.correo}
        Premium: {self.premium}""")