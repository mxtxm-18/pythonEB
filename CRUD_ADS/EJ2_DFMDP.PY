# DFMDP
# Funciones en Python
# Funcion simple .
import pyfiglet
from colorama import init, Fore, Back, Style
from rich.console import Console
init()
titulo = pyfiglet.figlet_format("Daniel")
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.GREEN + "Texto en color green")

usuarios_correcto="admin"
contraseña_correcta = "1234"

while True:
    print("INICIE SESION")
    usuario=input("Ingrese su usuario: ")
    contraseña= input("Ingrese su contraseña: ")

    #Verfica si lods datos estan vacios
    if usuario == " " or contraseña == " ":
        print("\n No puede dejar campos vacios \n")
        continue

    if usuario == usuarios_correcto and contraseña == contraseña_correcta:
        print("\n Acceso permitido")
        print("BIENVENIDO AL SISTEMA")
        break
    else:
        print("\n Usuario o contraseña incorrecta")
        print("Intente nuevamente")
#lista vacia para el menu
catalogo = []
#Mostrar mensaje de bienvenida
print("📚 BIENVENIDO AL SISTEMA DE GESTION DE BIBLIOTECA \n")
#Inciar bucle que termine cuando el usuario decida salir
while True: 
    #Mostar opciones de menu
    print("\n Seleccione una opción: ")
    print("1. Agregar un libro ➕")
    print("2. Eliminar un libro ✖️")
    print("3. Mostrar catalogo de libros💌")
    print("4. Salir")
# Solicitamos el usuario qeu ingrese su opcion
    opcion = input("Ingrese el numero de la opcion deseada 🎲: ")
# Opcion 1: Agregar libro
    if opcion == "1":
        libro = input("Ingrese el nombre del libro a agregar: ").strip()
        catalogo.append(libro)
        print(f"✅ Libro'{libro}' Agregado al catalogo.\n")
    # Opcion #2: Eliminar un plato 
    elif opcion == "2":
        libro = input("Ingres el nombre del Libro a eliminar").strip()
        if libro in catalogo: 
            catalogo.remove(libro)
            print(f"🚮 Libro '{libro}' eliminado del catalogo.\n")
        else: 
            print(f"⚠️ El libro '{libro}' no se encuentra en el catalogo. \n")
# Opcion #3: mostrar menu actual
    elif opcion =="3":
        if len(catalogo) == 0:
            print("📇 El catalogo esta vacio. No hay libros registrados.")
        else : 
            print("\n 📚 Catalogo de libros:")
            for i, libro in enumerate(catalogo, start = 1):
                print(f"{i}.{libro}")
    # Opcion 4: Salir del programa
    elif opcion == "4":
        print("👋 Gracias por usar el sistema de bibilioteca")
        break #Rompemos el bucle while para salir del programa
    #Si el usario escribe una opcion invalida
    else:
        print("🚫 Opcion invalida. Pro fabor ingrese un numero del 1 al 4.")