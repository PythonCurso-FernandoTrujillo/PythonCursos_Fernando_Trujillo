#<> precio final de un producto con iva. como python infiera tipos
precio = 500
iva = 0.16

def calcular_iva(dinero:float, iva: float) -> float:
    impuesto = dinero*iva
    return dinero+impuesto

total = calcular_iva(precio, iva)
print(f"Precio: {precio} \nIVA: {iva*100}% \nPrecio final: {total}")
#________________________________________________________________________

import functools
print("--Decoradores--")

def mi_decorador(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("Antes de la función")
        resultado = func(*args, **kwargs)
        print("Después de la función")
        return resultado
    return wrapper

@mi_decorador
def saludar(nombre):
    print(f"Hola, {nombre}")

saludar("Mundo")
