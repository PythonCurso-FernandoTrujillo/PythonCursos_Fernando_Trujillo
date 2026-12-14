#<> precio final de un producto con iva. como python infiera tipos
precio = 500
iva = 0.16

def calcular_iva(dinero:float, iva: float) -> float:
    impuesto = dinero*iva
    return dinero+impuesto

total = calcular_iva(precio, iva)
<<<<<<< HEAD
print(f"Precio: {precio} \nIVA: {iva*100:.0f}% \nPrecio final: {total}")
=======
print(f"Precio: {precio} \nIVA: {iva*100}% \nPrecio final: {total}")
>>>>>>> c697656b9645e33912de563c8e4b1b124b2a5221

print("_________________Ejercicio_02__________________")
# Medir el tiempo al incio y al final del DECORADOR de una funcion

from functools import wraps
from datetime import datetime
import time #from time import perf_counter

def medir_tiempo(funcion):
    @wraps(funcion)
    
    def funcion_modificada(*args, **kwargs):   
        hora_inicio = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        print(f"[{hora_inicio}] Antes de ejecutar la función")

        inicio = time.perf_counter()
        resultado = funcion(*args, **kwargs)
        duracion = time.perf_counter() - inicio

        hora_fin = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        print(f"[{hora_fin}] Después de ejecutar la función")
        print(f"Duracion de la ejecucion: {duracion:.4f} seg.")

        return resultado
    return funcion_modificada


@medir_tiempo
def procesar_datos():
    total = 0
    for numero in range(1000):
        total += numero
    return total
<<<<<<< HEAD
print(f"Resultado: {procesar_datos()}") 
=======
print(f"Resultado: {procesar_datos()}") 
>>>>>>> c697656b9645e33912de563c8e4b1b124b2a5221
