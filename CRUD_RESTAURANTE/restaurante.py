# DFMDP
# Funciones en Python
# Funcion simple 
import pyfiglet
from colorama import init, Fore, Back, Style
from rich.console import Console
init()
titulo = pyfiglet.figlet_format("Daniel")
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.GREEN + "Texto en color green")

def iniciar_restaurante():
    #lista vacia para el menu
    menu = []
    #Mostrar mensaje de bienvenida
    print("👨‍💼BIENVENIDO AL SISTEM DE MENU DE RESTAURANTE \n")
    #Inciar bucle que termine cuando el usuario decida salir
    while True: 
        #Mostar opciones de menu
        print("\n Seleccione una opción: ")
        print("1. Agregar un plato➕")
        print("2. Eliminar un plato ✖️")
        print("3. Mostrar el menu actual💌")
        print("4. Salir")
    # Solicitamos el usuario qeu ingrese su opcion
        opcion = input("Ingrese el numero de la opcion deseada 🎲: ")
    # Opcion 1: Agregar un plato
        if opcion == "1":
            nuevo_plato = input("Ingrese el nombre del palto a agregar: ").strip()
            menu.append(nuevo_plato)
            print(f"✅ plato'{nuevo_plato}' Agregado Correctamente el menu.")
        # Opcion #2: Eliminar un plato 
        elif opcion == "2":
            eliminar_plato = input("Ingres el nombre del plato a eliminar").strip()
            if eliminar_plato in menu: 
                menu.remove(eliminar_plato)
                print(f"Plato '{eliminar_plato}' eliminado del menu.")
            else: 
                print(f"El plato '{eliminar_plato}' no se encuentra en el menu")
    # Opcion #3: mostrar menu actual
        elif opcion =="3":
            if len(menu) == 0:
                print("📇 El menu esta vacio. no hay platos registrados.")
            else : 
                print("\n 🍽 Menu dle restaurante:")
                for idx, plato in enumerate(menu, start = 1):
                    print(f"{idx}.{plato}")
        # Opcion 4: Salir del programa
        elif opcion == "4":
            print("👋 Gracias por usar el sistema")
            break #Rompemos el bucle while para salir del programa
        #Si el usario escribe una opcion invalida
        else:
            print("🚫 Opcion invalida. Pro fabor ingrese un numero del 1 al 4.")