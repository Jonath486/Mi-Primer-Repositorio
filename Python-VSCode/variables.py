#Esto es un comentario de una sola linea
"""Esto es un comentario de
varias lineas"""

#Inicializando variables
nombre="""Nombre del estudiante"""
edad=15
estado=True
nota=5.0

#Mostrar el contenido de las variables print()
print(nombre)
print(edad)
print(estado)
print(nota)

#que tipo de dato contiene cada variable.
print(type(nombre))
print(type(edad))
print(type(estado))
print(type(nota))

#Vamos a utilizar la funcion input para recoger datos por medio del teclado.
nombre=input("¿Cual es tu nombre? ")
edad=input("¿Que edad tienes? ")
estado=input("¿En que estado te encuentras? ")
nota=input("¿Cual es tu nota? ")

#Para visualizar que guardamos en las variables anteriores
print("Hola, ",nombre, "Un gusto en conocerte")
print("Tu edad es:",edad)
print("Tu estado es:",estado)
print("Tu nota es:",nota)