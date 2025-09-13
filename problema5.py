#Escribir un programa que solicite al usuario que ingrese cuántos shows musicales ha visto en el último año y almacene ese número en una variable. 
#A continuación, mostrar en pantalla un valor de verdad (True o False - tipo de datos booleanos) que indique si el usuario ha visto más de 3 shows.

shows_musicales = int(input("Ingresar los numeros de shows: "))

if shows_musicales > 3:
    print (f"El usuario a visto mas de 3 shows")

else:
    print ("El usuario NO ha visto mas de 3 shows")

    