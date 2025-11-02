class Artista:
    def __init__(self, nombre, genero, popularidad):
        self.nombre = nombre
        self.genero = genero
        self.popularidad = popularidad

    def presentarse(self):
        print(f"¡Hola a todos! Somos {self.nombre} y venimos a tocar {self.genero}.")
        print(f"(Popularidad: {self.popularidad}/100)")

    def despedirse(self):
        print(f"¡Muchas gracias, público! ¡{self.nombre} se despide!")