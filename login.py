from datos import usuarios

def validar_credenciales():

    if len(usuarios) == 0:
        print("⚠️ No hay usuarios registrados.")
        return False

    contador = 3

    while contador > 0:

        usuario = input("Digite su nombre de usuario 🤌: ")
        contraseña = input("Digite su contraseña 🔑: ")

        for registro in usuarios:

            if (registro["usuario"] == usuario and
                registro["contraseña"] == contraseña):

                print("✅ Ingreso exitoso.")
                return True

        contador -= 1

        if contador > 0:
            print(f"❌ Credenciales incorrectas. Intentos restantes: {contador}")

    print("🔒 Cuenta bloqueada temporalmente.")
    return False