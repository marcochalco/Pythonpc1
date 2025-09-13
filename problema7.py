#Realiza un programa que lea dos números por teclado y permite elegir entre 3 opciones en un menú:
#- Mostrar una suma de los dos números
#- Mostrar una resta de los dos números (el primero menos el segundo)
#- Mostrar una multiplicación de los dos números
#- En caso de introducir una opción inválida, el programa informará de que no es correcta.

numero1 = float ( input( "Ingrese el primer numero: "))
numero2 = float ( input ("Ingrese el segundo numero: "))

print("\n Elija una opcion\n Opcion 1: suma los dos numeros \n Opcion 2: Resta el numero 1 menos numero 2 \n Opcion 3: Multiplica los dos numeros")

opcion = int (input ("Ingrese la opcion deseada: "))

if opcion == 1:
    suma = numero1 + numero2
    print (f"La suma de los numero es: {suma}")

elif opcion == 2:
    resta = numero1 - numero2
    print (f"La resta del numero uno menos dos es: {resta}")

elif opcion == 3:
    multiplicacion = numero1 * numero2
    print (f"La multiplicacion de los numeros es: {multiplicacion}")

else:
    print("Por favor elegir las opcines indicadas 1,2,3")

