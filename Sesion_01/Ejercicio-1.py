# lista de productos con nombre, precio y disponibilidad.
# logica para impr disponibles
# impr costo de los dos primeros
lista_prod = [
        {"nombre": 'monitor 40"', "precio": 500, "disponible": False} ,
        {"nombre": "teclado led", "precio": 600, "disponible": True} ,
        {"nombre": "RGTX 560", "precio": 4000, "disponible": False} ,
        {"nombre": "Liquid cooler", "precio": 2000, "disponible": True} 
        ]

print("\tTODOS LOS PRODUCTOS")

for ls in lista_prod:
        print("PRODUCTO:", ls)

print("\n\tPRODUCTOS DISPONIBLES")

for p in lista_prod:
        if p["disponible"]==True:
                print("DISPONIBLES:", p)

print("\n\tPrimeros dos Productos")

c = 0
while c < 2:
    print("PRIMEROS:", lista_prod[c])
<<<<<<< HEAD
    c += 1
=======
    c += 1
>>>>>>> c697656b9645e33912de563c8e4b1b124b2a5221
