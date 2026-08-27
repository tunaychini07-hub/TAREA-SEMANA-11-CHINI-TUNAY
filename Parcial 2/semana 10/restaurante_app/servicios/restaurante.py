from modelos.producto import Producto

class Restaurante:
    def __init__(self):
        self.productos = []

    def establecer_productos(self, productos: list):
        self.productos = productos

    def registrar_producto(self, nombre: str, precio: float, stock: int) -> bool:
        # Validar si ya existe un producto con el mismo nombre
        for p in self.productos:
            if p.nombre.lower() == nombre.strip().lower():
                raise ValueError("Ya existe un producto con ese nombre.")
        nuevo = Producto(nombre, precio, stock)
        self.productos.append(nuevo)
        return True

    def listar_productos(self) -> list:
        return self.productos

    def actualizar_producto(self, nombre: str, nuevo_precio: float, nuevo_stock: int) -> bool:
        for p in self.productos:
            if p.nombre.lower() == nombre.strip().lower():
                p.precio = p._validar_precio(nuevo_precio)
                p.stock = p._validar_stock(nuevo_stock)
                return True
        return False

    def eliminar_producto(self, nombre: str) -> bool:
        for p in self.productos:
            if p.nombre.lower() == nombre.strip().lower():
                self.productos.remove(p)
                return True
        return False