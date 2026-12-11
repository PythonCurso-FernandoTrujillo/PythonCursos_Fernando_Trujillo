def sumarImortes(*importes:int) -> 
        return sum(importes)
def mostrarDatos(**datos:str) -> 
        print(datos)
op = sumarImortes
print(op(*[4500,2500]))
mostrarDatos(clientes='Ana',canal='tienda')
