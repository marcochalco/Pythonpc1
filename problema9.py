##Imagina que acabas de abrir una nueva cuenta de ahorros que te ofrece el 4% de interés al año. 
#Estos ahorros debido a intereses, que no se cobran hasta finales de año, se te añaden al balance final de tu cuenta de ahorros.
#Escribir un programa que comience leyendo la cantidad de dinero depositada en la cuenta de ahorros, introducida por el usuario. 
#Después el programa debe calcular y mostrar por pantalla la cantidad de ahorros tras el primer, segundo y tercer años. 
#Redondear cada cantidad a dos decimales.

cantidad_depositada = float (input("Ingrese la cantidad depositada: "))

tasa_interes = 4

cantidad_final1 = cantidad_depositada * (1 + tasa_interes /100) ** 1

cantidad_final2 = cantidad_depositada * (1 + tasa_interes /100) ** 2

cantidad_final3 = cantidad_depositada * (1 + tasa_interes /100) ** 3

print (f"Saldo despues del primer año: ${round(cantidad_final1, 2)}")
print (f"Saldo despues del segundo año: ${round(cantidad_final2, 2)}")
print (f"Saldo despues del tercer año: ${round(cantidad_final3, 2)}")