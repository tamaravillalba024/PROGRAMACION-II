
class Tablero:
    def __init__(self):
        self.casillas = self.crear_tablero()

    def crear_tablero(self):
        return {
            0: {"descripcion": "Inicio", "accion": None},
            1: {"descripcion": "Nada sucede", "accion": lambda p, ps: print(f"{p.nombre} no tiene efecto en la casilla 1")},
            2: {"descripcion": "Pierde 1 turno", "accion": lambda p, ps: setattr(p, 'pierde_turno', True)},
            3: {"descripcion": "Avanza 3 casillas", "accion": lambda p, ps: p.avanzar(3)},
            4: {"descripcion": "Vuelve al inicio", "accion": lambda p, ps: p.ir_a(0)},
            5: {"descripcion": "Nada sucede", "accion": None},
            6: {"descripcion": "Retrocede 2 casillas", "accion": lambda p, ps: p.avanzar(-2)},
            7: {"descripcion": "Intercambia lugar con el último", "accion": lambda p, ps: p.ir_a(min(ps, key=lambda x: x.posicion).posicion)},
            8: {"descripcion": "Pierde 1 turno", "accion": lambda p, ps: setattr(p, 'pierde_turno', True)},
            9: {"descripcion": "Avanza al primero", "accion": lambda p, ps: p.ir_a(max(ps, key=lambda x: x.posicion).posicion)},
            10: {"descripcion": "Nada sucede", "accion": None}
        }

    def ejecutar_accion(self, personaje, personajes):
        casilla = self.casillas.get(personaje.posicion)
        if casilla and casilla["accion"]:
            casilla["accion"](personaje, personajes)
        else:
            print(f"{personaje.nombre} está en la casilla {personaje.posicion}. No pasa nada.")

    def mostrar_tablero(self, personajes):
        print("\nEstado del tablero:")
        for numero in range(11):
            ocupantes = [p.nombre for p in personajes if p.posicion == numero]
            descripcion = self.casillas[numero]["descripcion"]
            if ocupantes:
                print(f"Casilla {numero} ({descripcion}): {', '.join(ocupantes)}")
            else:
                print(f"Casilla {numero} ({descripcion}): -")
