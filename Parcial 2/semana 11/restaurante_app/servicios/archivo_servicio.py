import json
from pathlib import Path

class ArchivoServicio:
    @staticmethod
    def asegurar_directorio():
        """Crea la carpeta datos/ si no existe."""
        Path("datos").mkdir(parents=True, exist_ok=True)

    @classmethod
    def cargar_datos(cls, nombre_archivo: str) -> list:
        cls.asegurar_directorio()
        ruta = Path(f"datos/{nombre_archivo}")
        
        if not ruta.exists():
            return []  # Si el archivo no existe aún, retorna colección vacía
        
        try:
            with open(ruta, "r", encoding="utf-8") as archivo:
                return json.load(archivo)
        except json.JSONDecodeError:
            print(f"Error: El archivo {nombre_archivo} tiene un formato JSON inválido.")
            return []
        except PermissionError:
            print(f"Error: No hay permisos de lectura para el archivo {nombre_archivo}.")
            return []

    @classmethod
    def guardar_datos(cls, nombre_archivo: str, datos: list):
        cls.asegurar_directorio()
        ruta = Path(f"datos/{nombre_archivo}")
        
        try:
            with open(ruta, "w", encoding="utf-8") as archivo:
                json.dump(datos, archivo, indent=4, ensure_ascii=False)
        except PermissionError:
            print(f"Error: No hay permisos de escritura para el archivo {nombre_archivo}.")