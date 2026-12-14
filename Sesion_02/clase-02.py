# Funciones con Parametros <>
def saludar(nombre: str) -> str:
    return f"Hola {nombre} Bienvenido"

mensaje1 = saludar("Fer")
mensaje2 = saludar("Mark")
mensaje3 = saludar("Alan")
print(mensaje1)
print(mensaje2)
print(mensaje3)

# Funcion sin parametros   (None -> void)
def funcion_uno():
    print("imprime un Hola")

funcion_uno()

# Funcion con Parametro sin Reurn   
def funcion_dos(nombre: str):
    print(f"Hola como estas {nombre}")

funcion_dos("Diana")

# Funcion Sin parametro con Return 
def funcion_tres():
    return f"Hola mundo impresion"

valor = funcion_tres()
print(valor)

# Funcion con Paramtro y Return <>
def funcion_cuatro(num1: int, num2: int) -> str:
    return f"La suma es: {num1+num2}"

suma = funcion_cuatro(3,5)
print(suma)

'''Funcines indefinidas    *args - Argumentos posicionales 
                        **kwargs - Diccionario de Arg. con Nombre'''
def sumar_importes(*importes: int) -> int:
    return sum(importes)

def mostrar_datos(**datos: str) -> None:
    print(datos)

operacion = sumar_importes
print( operacion( *[4500,2500] ) )
mostrar_datos(clientes='Ana',canal='tienda')  

# parametros obligatorios y opcionales(al final)
#def resta(num1: int=1, num2: int=0, num3: int):   Error
def sumas(num1: int, num2: int=0, num3: int=5):
    return num1+num2+num3

print(sumas(3)) # 3 , 0 , 5 
print(sumas(3, 4)) # 3 , 4 , 5 
print(sumas(3, 4, 10)) # 3 , 4 , 10 
print(sumas(3, num3=8)) # 3 , 0 , 8  

#  *args (argumentos variables)
def sumar(*args):
    print(args)
    print(type(args))
    return sum(args)

print(f"El resultado es: {sumar(10,20,30,40)}")

#  **kwargs (argumentos variables por nombre)
def mostrar_informacion(**kwargs):
    print(type(kwargs))
    for clave, valor in kwargs.items():
        print(f"{clave}:{valor}")

mostrar_informacion(
    nombre="Andrew",
    edad=25,
    ciudad="cdmx" )

# Los 3 conceptos: obligatorios y opcionales, *args, **kwargs.
def registrar_usuario(nombre: str, edad: int, *args: str, **kwargs):
    print(f"\nNombre: {nombre} \nEdad: {edad}")

    print("\nOtros datos:")
    for dato in args:
        print(dato)
    
    print("\nPropiedades adicionales:")
    for clave, valor in kwargs.items():
        print(f"{clave}:{valor}")

registrar_usuario(
    "Barry Allen",
     28,
    "Desarrollador",
    "Python",
    ciudad="Mexico",
    activo=True ) 

# Generador
def folios():
    return [1,2,3,4,5,6,7,8,9,10]
print("Es el ",folios()[5]) 

def folios():                
    for folio in range(1,11):
        yield folio         #  return - yield

pedidos = folios()
print(next(pedidos))
print(next(pedidos))
print(next(pedidos))
print(next(pedidos))
print(next(pedidos))
print(list(pedidos))
# con Generados a un archivo de miles de registros log
'''def con_generador():
    with open("logs.log", "r", encoding="utf-8") as archivo:
        for linea in archivo:
            yield linea.strip()'''

            # Lambda     Maps    Filters
# Normal
def sumar(numero1, numero2):
    return numero1+numero2

resultado = sumar(10,20)
print(resultado)

#   Lambda            paramtros: expersion(op)

sumar = lambda numero1, numero2: numero1 + numero2

resultado = sumar(10,20)
print(resultado)

#   Map              aplica funcion cada elemento

precios = [100, 250, 500, 750, 1000]

def aplicar_iva(precio):
    return precio*1.16

precios_con_iva = map(
    aplicar_iva,
    precios 
    )
print(list(precios_con_iva))

#   Map + Lambda
precios = [150, 300, 650, 800, 950]

precios_con_iva = map(
    lambda precio: precio * 1.16,
    precios 
    ) 
print(list(precios_con_iva))

#  Filter <>  Aplica filtro sobre un iterable

precios = [100, 250, 500, 750, 1500]

def filtro(precio):
    return precio > 400

precios_filtrados = filter(
    filtro,
    precios
)
print(list(precios_filtrados))

# Filter + Lambda
precios_filtrados = filter(
    lambda precio: precio > 400,
    precios
)
print(list(precios_filtrados))

#  Sorted  
productos = [
    {"nombre": "teclado", "precio": 500} ,
    {"nombre": "mouse", "precio": 250} ,
    {"nombre": "monitor", "precio": 300} ,
    {"nombre": "audifonos", "precio": 750}
]
productos_ordenados = sorted(
    productos,
    key= lambda producto: producto["precio"]
)
for producto in productos_ordenados:
    print(producto)

#   Funcion Superior

def ejecutar_operacion(funcion, numero):
    return funcion(numero)

