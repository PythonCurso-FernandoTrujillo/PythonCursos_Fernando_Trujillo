print("** Hola 726 **")

# Listas

list_Numbers = [1,2,3,4,5]
print(list_Numbers)

list_Numbers.append(6)
print(list_Numbers)

list_any = [1,2,'a','b',True,None]
print(list_any)
print("posicion: ",list_any[1])

list_Numbers: list[int] = [7,8,9,10]
list_any: list[int|str|bool|None] = [1,'a',True,None] 

# Tuplas
tuple_Num = (1,2,3)
print(tuple_Num)
print("posicion: ",tuple_Num[1])

tuple_alf: tuple = ('a','b','c')
# !!! tuple_alf[0] = 'z'
print(tuple_alf)

# Diccionarios

dict_products = {
    "nombre": "Teclado",
    "precio": 500,
    "disponible": True
}
print("0", dict_products)

dict_products["nombre"] = "Mouse"
print("1", dict_products)

dict_products["marca"] = "Logitech"
print("2", dict_products)

del dict_products["marca"]
print("3", dict_products)

dict_products: dict[str,str | int | bool]

# SET
set_products = {
    "Teclado",
    "Mouse",
    "Monitor"
}
print(set_products)

set_products = {
    "monitor",
    "taclado",
    "mouse",
    "monitor",
    "ram"
}
print(set_products)

set_products.add("Pantalla")
print(set_products)
set_products.remove("mouse")
print(set_products)

set_products: set[str] = {
    "TeclAdo",
    "moUse",
    "monitoR"
}

# Type Hints

Number: int = 50
print(Number, type(Number))

Number = "hola" 
print(Number, type(Number))


# Asignacion Multiple

x, y, z = 10, 20, 30
print(x,y,z)

x = y = z = 0
print(x,y,z)

# Coencidencias en Texto

text = "Hola mundo , Adios mundo"
if "Hola" in text or "Adios" in text:
    print("Se encontro la palabra en el Texto")
else:
    print("No se encontro la palabra en el texto.")
     