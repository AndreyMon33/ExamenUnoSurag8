# jugadores.py

import random

def lista_jugadores():

    jugadores_tenis = []

    nombres = [
        "Carlos Alcaraz",
        "Jannik Sinner",
        "Novak Djokovic",
        "Daniil Medvedev",
        "Juan Arenas",
        "Stefanos Tsitsipas",
        "Casper Ruud",
        "Taylor Fritz",
        "Holger Rune",
        "Andrey Monsalve"
    ]

    paises = [
        "España",
        "Italia",
        "Serbia",
        "Rusia",
        "Alemania",
        "Grecia",
        "Noruega",
        "Estados Unidos",
        "Namekusei"
    ]

    for i in range(10):

        jugador = {
            "id": i + 1,
            "nombre": random.choice(nombres),
            "pais": random.choice(paises),
            "edad": random.randint(18, 40),
            "partidosGanados": [
                random.randint(1, 20),
                random.randint(1, 20),
                random.randint(1, 20)
            ],
            "estado": random.choice(["ACTIVO", "LESIONADO"])
        }

        jugadores_tenis.append(jugador)

    return jugadores_tenis
