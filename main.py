from contenido import Contenido
from cancion import Cancion
from artista import Artista
from album import Album

def main():

    c1 = Cancion("belly jean","15 minutos","pop")
    a1= Artista("Michael Jackson","Hombre")
    b1= Album("Bad",1987)
    a1.crear_cancion(c1)
    a1.mostrar_informacion()

if __name__ == "__main__":
    main()