import json
from pathlib import Path
from modelos.producto import Producto

class ArchivoServicio:
    def __init__(self, ruta: str = "datos/productos.json"):
        self.ruta = Path(ruta)

    def cargar_productos(self) -> list:
        if not self.ruta.exists():
            return []
        try:
            with open(self.ruta, "r", encoding="utf-8") as f:
                datos = json.load(f)
                return [Producto(p["nombre"], p["precio"], p["stock"]) for p in datos]
        except (json.JSONDecodeError, KeyError, ValueError):
            print("Error: El archivo JSON está corrupto o tiene formato inválido.")
            return []
        except PermissionError:
            print("Error: Sin permisos para leer el archivo.")
            return []

    def guardar_productos(self, productos: list):
        try:
            self.ruta.parent.mkdir(parents=True, exist_ok=True)
            with open(self.ruta, "w", encoding="utf-8") as f:
                json.dump([p.a_diccionario() for p in productos], f, indent=4, ensure_ascii=False)
        except PermissionError:
            print("Error: Sin permisos para escribir en el archivo.")