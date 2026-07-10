from registro import registrar_usuario
from login import validar_credenciales
from jugadores import lista_jugadores


def menu_jugadores():

    jugadores = lista_jugadores()

    while True:
        print("\n===== MENÚ JUGADORES =====")
        print("1. Mostrar jugadores")
        print("2. Ordenar por partidos ganados")
        print("3. Cerrar sesión")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":

            for jugador in jugadores:
                print("----------------------")
                print(f"ID: {jugador['id']}")
                print(f"Nombre: {jugador['nombre']}")
                print(f"País: {jugador['pais']}")
                print(f"Edad: {jugador['edad']}")
                print(f"Partidos ganados: {sum(jugador['partidosGanados'])}")
                print(f"Estado: {jugador['estado']}")


        elif opcion == "2":

            ordenados = sorted(
                jugadores,
                key=lambda x: sum(x["partidosGanados"])
            )

            print("\nJugadores ordenados:")

            for jugador in ordenados:
                print(
                    jugador["nombre"],
                    "-",
                    sum(jugador["partidosGanados"]),
                    "partidos ganados"
                )


        elif opcion == "3":
            print("Sesión cerrada correctamente.")
            break


        else:
            print("Opción inválida")


def menu_principal():
    while True:
        print("Bienvenido al sistema de lista de jugadores")
        print("*******************************************")
        print("1. Registrarse")
        print("2. Iniciar sesión")
        print("3. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_usuario()

        elif opcion == "2":
            if validar_credenciales():
                menu_jugadores()

        elif opcion == "3":
            print("¡Hasta luego!")
            break

        else:
            print("Opción no válida. Intente nuevamente.")


menu_principal()