nombre = input("¿Cómo te llamas? ")
edad = int(input("¿Cuántos años tienes? "))

# Calcular el año en que cumplirá 100 años
import datetime
año_actual = datetime.datetime.now().year
año_cien = año_actual + (100 - edad)

# Mostrar el resultado
print(f"Hola {nombre}, cumplirás 100 años en el año {año_cien}.")
