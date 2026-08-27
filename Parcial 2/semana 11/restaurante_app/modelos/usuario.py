class Usuario:
    def __init__(self, identificacion: str, nombre: str, correo: str):
        self.identificacion = identificacion
        self.nombre = nombre
        self.correo = correo

    def a_diccionario(self) -> dict:
        """Convierte el usuario a diccionario para JSON."""
        return {
            "identificacion": self.identificacion,
            "nombre": self.nombre,
            "correo": self.correo
        }

    @classmethod
    def de_diccionario(cls, d: dict):
        """Reconstruye el objeto Usuario desde un diccionario JSON."""
        return cls(d["identificacion"], d["nombre"], d["correo"])