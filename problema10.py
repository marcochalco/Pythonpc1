import math

a = float(input("Ingrese el coeficiente a: "))
b = float(input("Ingrese el coeficiente b: "))
c = float(input("Ingrese el coeficiente c: "))

if a == 0:
    if b == 0:
        if c == 0:
            print("Todos los números son solución (ecuación indeterminada).")
        else:
            print("La ecuación no tiene solución (inconsistente).")
    else:
        x = -c / b
        print(f"La ecuación es lineal. Solución única: x = {round(x, 2)}")
else:
    
    discriminante = b**2 - 4*a*c

    if discriminante > 0:
        x1 = (-b + math.sqrt(discriminante)) / (2*a)
        x2 = (-b - math.sqrt(discriminante)) / (2*a)
        print(f"La ecuación tiene dos soluciones reales: x1 = {round(x1, 2)}, x2 = {round(x2, 2)}")
    elif discriminante == 0:
        x = -b / (2*a)
        print(f"La ecuación tiene una solución única: x = {round(x, 2)}")
    else:
        print("Ecuación no presenta solución real.")
