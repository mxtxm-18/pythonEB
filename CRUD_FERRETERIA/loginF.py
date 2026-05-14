ussuario_correcto = "chusito"
contraseña_correcta = "nopudeconsamantha"
import ferreteria
import pwinput
# Bucle del login
while True:
    print("****** INICIO DE SESION ******")
    # Solicitar datos
    usuario = input("Ingrese su usuario: ")
    contraseña = pwinput.pwinput(prompt="Ingrese su contraseña: ", mask="*a")

    # verificar si los datos estan vacios
    if usuario == "" or contraseña == "":
        print("\n No puede dejar campos vacios.\n")
        continue

    if  usuario == ussuario_correcto and contraseña == contraseña_correcta:
        print("\n Acceso permitido ")
        print("-----BIENVENIDO AL SISTEMA DE FERRETERIA-----\n")

                # Aquí se inicia el archivo biblioteca
        ferreteria.iniciar_ferreteria()
        break
    else:
        print("\n Usuario o contraseña incorrecta")
        print("Intente nuevamente")
