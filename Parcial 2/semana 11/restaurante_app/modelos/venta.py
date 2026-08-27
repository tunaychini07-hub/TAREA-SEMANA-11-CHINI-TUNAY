class Venta:
    def __init__(self, usuario_id: str, producto_codigo: str, cantidad: int):
        self.usuario_id = usuario_id
        self.producto_codigo = producto_codigo
        self.cantidad = cantidad

    def a_diccionario(self) -> dict:
        """Convierte la venta a diccionario para almacenarla en JSON."""
        return {
            "usuario_id": self.usuario_id,
            "producto_codigo": self.producto_codigo,
            "cantidad": self.cantidad
        }

    @classmethod
    def de_diccionario(cls, d: dict):
        """Reconstruye el objeto Venta desde un diccionario JSON."""
        return cls(d["usuario_id"], d["producto_codigo"], int(d["cantidad"]))