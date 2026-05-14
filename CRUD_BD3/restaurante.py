#Importa la librería que permite conectar Python con MySQL
import mysql.connector

# Conexión a MySQL 
conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456789",
    database="restaurante_db"
)
# Crea un cursor, que sirve para enviar instrucciones SQL desde Python hacia MySQL.
cursor = conexion.cursor()

#lista vacia para el menu
# menu = []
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
# Opcion 1: Agregar Libro
    if opcion == "1":
        plato = input("Ingrese el nombre del plato a agregar: ").strip()
#catalogo.append(libro) Se elimina esta funcion de append
#Prepara una instrucción SQL para insertar un libro en la tabla libros.
        if plato:
            sql = "INSERT INTO platos (nombre) VALUES (%s)"
            valores = (plato,)
            #Ejecuta la instrucción SQL usando el valor ingresado por el usuario.
            cursor.execute(sql, valores)
            #Guarda definitivamente el cambio en la base de datos.
            conexion.commit()

            print(f"✅ plato '{plato}' agregado al catálogo.\n")
        else:
            print("⚠ No puede agregar un plato vacío.\n")
# Opcion 2: Eliminar Libro
    elif opcion == "2":
        plato = input("Ingrese el nombre del platillo a eliminar: ").strip()
#if libro in catalogo:
    #Prepara la instrucción SQL para eliminar el libro que coincida con el nombre.
        sql = "DELETE FROM platos WHERE nombre = %s"
        valores = (plato,)
        #Ejecuta la instrucción para eliminar el libro.
        cursor.execute(sql, valores)
        #Guarda el cambio en la base de datos.
        conexion.commit()
        #Verifica si se eliminó al menos un registro.
        if cursor.rowcount > 0:
            print(f"🗑 plato '{plato}' eliminado del catálogo.\n")
        else:
            print(f"⚠ El plato '{plato}' no se encuentra en el catálogo.\n")

    elif opcion == "3":
        #Ejecuta una consulta para obtener todos los libros registrados.
        cursor.execute("SELECT id, nombre FROM platos")
        #Guarda todos los resultados obtenidos en la variable libros.
        platos = cursor.fetchall()
        #Verifica si no hay libros registrados.
        if len(platos) == 0:
            print("📖 El menu está vacío. No hay platos registrados.\n")
        else:
            print("\n📚 menu de platillos:")
            #Recorre uno por uno los libros obtenidos de MySQL.
            for plato in platos:
                #Muestra el id y el nombre del libro.
                #libro[0] representa el ID.
                #libro[1] representa el nombre.
                print(f"{plato[0]}. {plato[1]}")
            print()

    elif opcion == "4":
        print("👋 Gracias por usar el sistema de restaurante. ¡Hasta pronto!")
        #Rompe el ciclo while y finaliza el menú.
        break

    else:
        print("❌ Opción inválida. Ingrese un número del 1 al 4.\n")
#Cierra el cursor.
cursor.close()
#Cierra la conexión con MySQL.
conexion.close()