from datos import usuarios

def registrar_usuario():
    print("\n===== REGISTRO DE USUARIO =====")

    usuario = input("Ingrese un nombre de usuario: ")
    contraseña = input("Ingrese una contraseña: ")

    for registro in usuarios:
        if registro["usuario"] == usuario:
            print("❌ Ese nombre de usuario ya está registrado.")
            return

    nuevo_usuario = {
        "usuario": usuario,
        "contraseña": contraseña
    }

    usuarios.append(nuevo_usuario)

    print("✅ Usuario registrado correctamente.")