class Contenido:
    def __init__(self, titulo, duracion):
        self.titulo = titulo
        self.duracion = duracion

    def reproducir(self):
        return f"Se esta reproduciendo {self.titulo}"

    def mostrar_informacion(self):
        print(f"--INFORMACION--\n")
        print(f"--Titulo: {self.titulo}")
        print(f"--Duracion: {self.duracion}")