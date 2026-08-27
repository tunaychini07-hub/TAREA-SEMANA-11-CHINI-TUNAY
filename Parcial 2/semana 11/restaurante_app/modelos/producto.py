class Producto:
    def __init__(self, codigo: str, nombre: str, precio: float, stock: int):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.stock = stock  # Utiliza el setter para validar

    @property
    def stock(self) -> int:
        return self._stock

    @stock.setter
    def stock(self, valor: int):
        if valor < 0:
            raise ValueError("El stock no puede ser negativo.")
        self._stock = valor

    def vender(self, cantidad: int):
        """Disminuye el stock al realizar una venta."""
        if cantidad > self._stock:
            raise ValueError("Stock insuficiente.")
        self._stock -= cantidad

    def a_diccionario(self) -> dict:
        """Convierte el objeto a diccionario para guardarlo en JSON."""
        return {
            "codigo": self.codigo,
            "nombre": self.nombre,
            "precio": self.precio,
            "stock": self.stock
        }

    @classmethod
    def de_diccionario(cls, d: dict):
        """Reconstruye el objeto Producto desde un diccionario JSON."""
        return cls(d["codigo"], d["nombre"], float(d["precio"]), int(d["stock"]))