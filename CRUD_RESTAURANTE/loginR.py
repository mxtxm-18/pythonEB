ussuario_correcto = "chusit"
contraseña_correcta = "samantha1234"
import restaurante
# Bucle del login
while True:
    print("****** INICIO DE SESION ******")
    # Solicitar datos
    usuario = input("Ingrese su usuario: ")
    contraseña = input("Ingrese su contraseña: ")

    # verificar si los datos estan vacios
    if usuario == "" or contraseña == "":
        print("\n No puede dejar campos vacios.\n")
        continue

    if  usuario == ussuario_correcto and contraseña == contraseña_correcta:
        print("\n Acceso permitido ")
        print("-----BIENVENIDO AL SISTEMA DE RESTAURANTE-----\n")

                # Aquí se inicia el archivo biblioteca
        restaurante.iniciar_restaurante()
        break
    else:
        print("\n Usuario o contraseña incorrecta")
        print("Intente nuevamente")
