# -> <>
class Producto:
    ''' Clase Producto: Almacena un nombre y precio de un articulo.  '''
    def __init__(self, nombre: str, precio: float):
        self.nombre = nombre
        self.precio = precio

@property
def precio(self) -> float:
    ''' Getter: permite acceder a .precio  '''
    return self._precio

@precio.setter
def precio(self, precioNuevo: float):
    ''' Setter: Asigna el valor de precio  '''
    if precioNuevo <= 0:
        raise ValueError("El precio debe ser mayor a cero.")
    self._precio = precioNuevo

def __str__(self) -> str:
    ''' Convierte a String'''
    return f"Producto: {self.nombre} | {self.precio}"

productoRandom = Producto("Telefono", 1800.50)
print(f"Procduto: {productoRandom.nombre} con costo de {productoRandom.precio}")

# Getter y Setter
productoRandom.nombre = "Laptop"
productoRandom.precio = 10.7
print(f"Procduto: {productoRandom.nombre} con costo de {productoRandom.precio}")

# Metodos Magicos - metodos nativos
print(f"Metodo magico: {productoRandom}")

# Herencia
class Animal:
    def hablar(self):
        print("El animal hace un sonido")

class Perro(Animal):
    def hablar(self):
        print("wof wof")

class Gato(Animal):
    def hablar(self):
        print("miau miau")

mascotas = [Perro(), Gato()]

for masc in mascotas:
    masc.hablar()


# Mixin
class LogsMixin:
    def log_data(self, mensaje: str):
        print(f"Ejecucion de servicio - {mensaje} ")

class Cliente(LogsMixin):
    def ejecutar_proceso(self):
        print("Genera un pago")
        self.log_data("Desde cliente")

class Proveedor(LogsMixin):
    def ejecutar_venta(self):
        print("Procede con algun trigger de BD")
        self.log_data("Desde proveedor")

clienteA = Cliente()
proveedorB = Proveedor()

proveedorB.ejecutar_venta()
clienteA.ejecutar_proceso()
print("__________________________________________________")
class Motor:
    def __init__(self, tipo: str):
        self.tipo = tipo
class Rueda:
    def __init__(self, tamaño: int):
        self.tamaño = tamaño

class Coche:
    def __init__(self, motor: Motor, ruedas: list[Rueda]):
        self.motor  = motor
        self.reudas = ruedas

    def encender(self, signal: bool):
        if signal == True:
            print("Encender el auto")
        else:
            print("Apagar el auto") 

lista_ruedas = [Rueda(15), Rueda(17), Rueda(19), Rueda(21)]
motor = Motor("V6") 
carro = Coche(motor, lista_ruedas)
carro.encender(True)
print("__________________________________________________")
# Dataclass
from dataclasses import dataclass

@dataclass
class ProductoDto:
    nombre: str
    precio: float

ProductoDto2 = ProductoDto("Teclado", 456.52)
print(f"Producto de Dataclass: {ProductoDto2.nombre}")
print("__________________________________________________")
# Patrones de Diseño
class Singleton:
    _instancia = None

    def __new__(cls,*args,**kwargs):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
        return cls._instancia
obj1 = Singleton()
obj2 = Singleton()
print(obj1 is obj2)
print("__________________________________________________")
    # injeccion de dependencias 

#contenedor manual
class Contenedor:
    def __init__(self,):
        self._registro = {}

    def registrar(self, nombre, proveedor):
        self._registro[nombre] = proveedor

    def resuelve(self, nombre):
        self._registro[nombre]()
'''
class Logger:
    def info(self, msg):
        print(f"(INFO) -- {msg}") 

class SerivicioOreden:
    def __init__(self, logger):
        self.logger = logger
    
    def procesar(self):
        self.logger.info("Procesando orden...") 

# instanciacion
service = SerivicioOreden(Logger())

contenedor = Contenedor()
contenedor.registrar("logger", Logger)
contenedor.registrar("servicie", lambda: SerivicioOreden(contenedor.resuelve("logger")))

loggerInjecta = contenedor.resuelve("logger")
serviceinjectado = contenedor.resuelve("service")
serviceinjectado2 = contenedor.resuelve("service")
serviceinjectado3 = contenedor.resuelve("service")  '''
print("__________________________________________________")#pip install dependency_injector
from dependency_injector import containers, providers

class Logger:
    def info(self, msg):
        print(f"(INFO) -- {msg}") 

class Repositorio:
    def guardar(self, data):
        print(f"Imprimiendo datos --- {data}")

class SerivicioOreden:
    def __init__(self, logger, repo):
        self.logger = logger
        self.repo = repo
    
    def procesar(self):
        self.logger.info("Procesando orden...")
        self.repo.guardar("Guardando")

class Container(containers.DeclarativeContainer):
    logger = providers.Singleton(Logger)
    repo = providers.Factory(Repositorio)
    servicio_orden = providers.Factory(SerivicioOreden, repo=repo, logger=logger)

container_injector = Container()

servicio_orden_injectado = container_injector.service_orden()

servicio_orden_injectado.procesar()