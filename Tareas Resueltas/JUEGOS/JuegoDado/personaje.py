class Personaje:
    def __init__(self, nombre):
        self.nombre = nombre
        self.pierde_turno = False
        self.posicion = 0

    def avanzar(self, cantidad):
        self.posicion += cantidad
        if self.posicion > 10:
            self.posicion = 10
        elif self.posicion < 0:
            self.posicion = 0
    
    def ir_a(self, numero):
        self.posicion = numero

    def mostrar_estado(self):
        print(f"{self.nombre} está en la casilla {self.posicion}")

    def getnombre(self):
        self.nombre=input("ingrese el nombre del primer jugador:")

    def __str__(self):
        return f"{self.nombre}"

        