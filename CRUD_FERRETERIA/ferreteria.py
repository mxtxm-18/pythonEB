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

def iniciar_ferreteria():
    #lista vacia para el menu
    inventario = []
    #Mostrar mensaje de bienvenida
    print("🦺 BIENVENIDO AL SISTEMA DE GESTION DE FERRETERIA \n")
    #Inciar bucle que termine cuando el usuario decida salir
    while True: 
        #Mostar opciones de menu
        print("\n Seleccione una opción: ")
        print("1. Agregar un producto ➕")
        print("2. Eliminar un producto ✖️")
        print("3. Mostrar inventario 💌")
        print("4. Salir")
    # Solicitamos el usuario qeu ingrese su opcion
        opcion = input("Ingrese el numero de la opcion deseada 🎲: ")
    # Opcion 1: Agregar libro
        if opcion == "1":
            producto = input("Ingrese el nombre del producto a agregar: ").strip()
            inventario.append(producto)
            print(f"✅ Producto'{producto}' Agregado al inventario.\n")
        # Opcion #2: Eliminar un plato 
        elif opcion == "2":
            producto = input("Ingres el nombre del producto a eliminar").strip()
            if producto in inventario: 
                inventario.remove(producto)
                print(f"🚮 Producto '{producto}' eliminado del inventario.\n")
            else: 
                print(f"⚠️ El producto '{producto}' no se encuentra en el inventario. \n")
    # Opcion #3: mostrar menu actual
        elif opcion =="3":
            if len(inventario) == 0:
                print("📇 El inventario esta vacio.")
            else : 
                print("\n 📜 Catalogo actual:")
                for i, producto in enumerate(inventario, start = 1):
                    print(f"{i}.{producto}")
        # Opcion 4: Salir del programa
        elif opcion == "4":
            print("👋 Gracias por usar el sistema de Ferreteria")
            break #Rompemos el bucle while para salir del programa
        #Si el usario escribe una opcion invalida
        else:
            print("🚫 Opcion invalida. Pro fabor ingrese un numero del 1 al 4.")