ussuario_correcto = "botecit"
contraseña_correcta = "ruanoS6767"
import biblioteca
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
        print("-----BIENVENIDO AL SISTEMA DE BIBLIOTECA-----\n")

                # Aquí se inicia el archivo biblioteca
        biblioteca.iniciar_sistema()
        break
    else:
        print("\n Usuario o contraseña incorrecta")
        print("Intente nuevamente")
