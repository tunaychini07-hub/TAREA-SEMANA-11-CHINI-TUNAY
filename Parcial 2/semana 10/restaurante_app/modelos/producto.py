class Producto:
    def __init__(self, nombre: str, precio: float, stock: int):
        self.nombre = self._validar_nombre(nombre)
        self.precio = self._validar_precio(precio)
        self.stock = self._validar_stock(stock)

    def _validar_nombre(self, nombre: str) -> str:
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("El nombre no puede estar vacío.")
        return nombre.strip()

    def _validar_precio(self, precio: float) -> float:
        if not isinstance(precio, (int, float)) or precio <= 0:
            raise ValueError("El precio debe ser mayor a cero.")
        return float(precio)

    def _validar_stock(self, stock: int) -> int:
        if not isinstance(stock, int) or stock < 0:
            raise ValueError("El stock no puede ser negativo.")
        return int(stock)

    def a_diccionario(self) -> dict:
        return {"nombre": self.nombre, "precio": self.precio, "stock": self.stock}