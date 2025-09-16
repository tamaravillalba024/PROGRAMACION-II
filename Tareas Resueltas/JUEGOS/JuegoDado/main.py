import sys, time
from personaje import Personaje
from dado import animacion_dado
from tablero import Tablero




def ingresar_personaje():
    jugadores=[]
    contador=len(jugadores)
    while (contador<=6):
        nombre=input(f"Introduce el nombre del jugador {contador+1} (o ENTER si quieres salir):")
        if  not nombre=="":
            jugador=Personaje(nombre)
            jugadores.append(jugador)
            contador+=1
        else:
            break
    if contador<2:
        print("Se necesita al menos dos jugadores")
        sys.exit()
    else:
        return jugadores
        
def turno(jugadores):
    resultados_usados=[]
    orden={}
    for i,jugador in enumerate(jugadores):
        opcion=input(f'Presiona ENTER para lanzar el dado del jugador {jugador.nombre}')
        if opcion=="":
            if len(jugadores) == 6 and i == 5:
                faltante = list(set(range(1, 7)) - set(resultados_usados))[0]
                print(f"{jugador.nombre} no necesita tirar. Se le asigna el número restante: {faltante}")
                resultado = faltante
            else:
                resultado=animacion_dado()
                print(f"\n¡Salió el número {resultado}!")  
                while resultado in resultados_usados:
                    opcion=input("Ese resultado ya salió, vuelve a presionar enter para tirar el dado")
                    if opcion=="":
                        resultado = animacion_dado()
                        print(f"\n¡Salió el número {resultado}!")  
            resultados_usados.append(resultado)
            orden[jugador]=resultado
            
    
    orden_final = sorted(orden.items(), key=lambda x: x[1], reverse=False)
    jugadores_ordenados=[jugador for jugador, resultado in orden_final]

    for i, jugador in enumerate(jugadores_ordenados):
        print(f"El turno {i+1} le corresponde a {jugador}")
    
    return jugadores_ordenados


def main():
    ingreso_jugadores = ingresar_personaje()  
    orden_jugadores = turno(ingreso_jugadores)  
    tablero = Tablero()
    ganador = None
    ronda = 1
    time.sleep(3) 
    input("\nPresiona ENTER para comenzar el juego...")
    print("\n🎮 ¡Comienza la carrera hasta la casilla 10!\n")
    tablero.mostrar_tablero(orden_jugadores)

    while not ganador:
        print(f"\nRonda {ronda}")
        for jugador in orden_jugadores:
            if jugador.pierde_turno:
                print(f"{jugador.nombre} pierde este turno.")
                jugador.pierde_turno = False
                continue

            input(f"{jugador.nombre}, presiona ENTER para tirar el dado...")
            tirada = animacion_dado()
            print(f"{jugador.nombre} sacó un {tirada}")
            jugador.avanzar(tirada)

            tablero.ejecutar_accion(jugador, orden_jugadores)

            if jugador.posicion == 10:
                ganador = jugador
                break

        tablero.mostrar_tablero(orden_jugadores)
        ronda += 1

    print(f"\n🏆 ¡{ganador.nombre} ha ganado la carrera!")


if __name__ == "__main__":
    main()