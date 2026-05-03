#Esto es un comentario de una sola linea
"""Esto es un comentario de
 varias lineas"""

#inicializando variables
Nombre = "Luis Santiago Mendoza Duarte"
edad = 14
estado =True
nota = 5.0

#mostrar el contenido de las variables con la funcion print()
print(Nombre)
print(edad)
print(estado)
print(nota)

#que tipo de dato contiene cada variable. 
print(type(Nombre))
print(type(edad))
print(type(estado))
print(type(nota))

#vamos a utilizar la funcion input para recoger datos por medio del teclado.
nombre=input(" como te llamas?")
edad=input( "¿Qué edad tienes?")
estado=input("¿En que estado te cuentras?")
nota=input("Cual es tu nota? ")

#para visualizar que guardamos en las variables anteriores
print("Hola,", nombre, "un gusto conocerte")
print("Tu edad es:", edad)
print("Tu estado es:",estado)
print("tu nota es:",nota)