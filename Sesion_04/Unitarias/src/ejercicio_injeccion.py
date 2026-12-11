### copia ###
from dependency_injector import containers, providers

class Logger:
    def info(self, msg):
        print(f"(INFO) -- {msg}") 

class Repositorio:
    def guardar(self, data):
        print(f"Imprimiendo datos --- {data}")

class SerivicioOrden:
    def __init__(self, logger, repo):
        self.logger = logger
        self.repo = repo
    
    def procesar(self):
        self.logger.info("Procesando orden...")
        self.repo.guardar("Guardando")

class Container(containers.DeclarativeContainer):
    logger = providers.Singleton(Logger)
    repo = providers.Factory(Repositorio)
    servicio_orden = providers.Factory(SerivicioOrden, repo=repo, logger=logger)

container_injector = Container()

servicio_orden_injectado = container_injector.service_orden()

servicio_orden_injectado.procesar()