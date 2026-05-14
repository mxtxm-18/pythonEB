# Funciones en Python
# Funcion con return

'''
return resultado -----> envia el valor final al lugar donde se llamo la funcion

sumar (5, 10) devuelve 15 y lo guardamos en total
'''

# Definimos una funcion que suma dos numeros (valores)
def sumar (a,b):
    resultado = a + b
    return resultado
# guardamos la funcion y valor que retorne
total = sumar (a=5, b=10)
# mostramos el resultado
print("La suma es: ", total)