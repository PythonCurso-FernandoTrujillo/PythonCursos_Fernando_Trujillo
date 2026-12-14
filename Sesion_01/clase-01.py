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

# Condicional <>
edad = 20 
if edad >= 18:
    msj = "mayor de edad"
else:
    msj = "menor de edad"
print(msj)


msj = "es un adulto" if edad >= 18 else "es un niño"         
print(msj)

# Bucle con Break
for n in range(5):
    if n == 3:
        print("se obtiene el valor de 3")
        break
    else:
        print("sin break se ejecuta el else")

# for each, while <>

frutas = ["manzanas", "platanos", "uvas"]

for f in frutas:
    print(f"me gustan las: {f}")  

contador = 1
while contador <= 3:
    print("numero:",contador)
<<<<<<< HEAD
    contador += 1            
=======
    contador += 1   
>>>>>>> c697656b9645e33912de563c8e4b1b124b2a5221
