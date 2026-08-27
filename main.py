from contenido import Contenido
from cancion import Cancion
from artista import Artista
from album import Album
from playlist import Playlist
from podcast import Podcast
from usuario import Usuario

def main():

    c1 = Cancion("belly jean","15 minutos","pop")
    c2= Cancion("just migt","3 minutos", "pop")
    a1= Artista("Michael Jackson","Hombre")
    b1= Album("Bad",1987)
    a1.crear_cancion(c1)
    a1.mostrar_informacion()
    b1.crear_album(c1)
    b1.mostrar_informacion()
    p1 = Playlist("mis favs", "mis favoritas")
    p1.agrega_cancion(c1)
    p1.agrega_cancion(c2)
    p1.mostrar_playlist()
    p1.eliminar_cancion("just migt")
    p1.mostrar_playlist()

if __name__ == "__main__":
    main()