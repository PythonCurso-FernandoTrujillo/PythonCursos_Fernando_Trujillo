import requests                                                               # python -m pip install requests <>
from paquete_dos.modulo1 import *
import json

def obtener_datos(url: str) -> dict | None:
    try:
        response = requests.get(url)
        return response.json()
    except requests.exceptions.RequestException as e:
        raise DatosPokemonError(f"Error al obenter los datos de la url: {url}")
    except Exception as e:
        print(f"{e}")
  