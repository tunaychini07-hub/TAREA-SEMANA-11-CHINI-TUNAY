from modelos.producto import Producto
from modelos.usuario import Usuario
from modelos.venta import Venta
from servicios.archivo_servicio import ArchivoServicio

class Restaurante:
    def __init__(self):
        self._productos: list[Producto] = []
        self._usuarios: list[Usuario] = []
        self._ventas: list[Venta] = []
        self.cargar_todo()

    def cargar_todo(self):
        # Cargar productos
        p_datos = ArchivoServicio.cargar_datos("productos.json")
        self._productos = [Producto.de_diccionario(p) for p in p_datos]
        
        # Cargar usuarios
        u_datos = ArchivoServicio.cargar_datos("usuarios.json")
        self._usuarios = [Usuario.de_diccionario(u) for u in u_datos]
        
        # Cargar ventas
        v_datos = ArchivoServicio.cargar_datos("ventas.json")
        self._ventas = [Venta.de_diccionario(v) for v in v_datos]

    def guardar_productos(self):
        ArchivoServicio.guardar_datos("productos.json", [p.a_diccionario() for p in self._productos])

    def guardar_usuarios(self):
        ArchivoServicio.guardar_datos("usuarios.json", [u.a_diccionario() for u in self._usuarios])

    def guardar_ventas(self):
        ArchivoServicio.guardar_datos("ventas.json", [v.a_diccionario() for v in self._ventas])

    def registrar_usuario(self, identificacion: str, nombre: str, correo: str):
        if any(u.identificacion == identificacion for u in self._usuarios):
            raise ValueError("El usuario ya está registrado.")
        nuevo_usuario = Usuario(identificacion, nombre, correo)
        self._usuarios.append(nuevo_usuario)
        self.guardar_usuarios()

    def registrar_producto(self, codigo: str, nombre: str, precio: float, stock: int):
        if any(p.codigo == codigo for p in self._productos):
            raise ValueError("El producto ya existe.")
        nuevo_producto = Producto(codigo, nombre, precio, stock)
        self._productos.append(nuevo_producto)
        self.guardar_productos()

    def buscar_usuario(self, identificacion: str) -> Usuario | None:
        for u in self._usuarios:
            if u.identificacion == identificacion:
                return u
        return None

    def buscar_producto(self, codigo: str) -> Producto | None:
        for p in self._productos:
            if p.codigo == codigo:
                return p
        return None

    def vender_producto(self, codigo_producto: str, identificacion_usuario: str, cantidad: int) -> bool:
        usuario = self.buscar_usuario(identificacion_usuario)
        producto = self.buscar_producto(codigo_producto)

        if usuario is None or producto is None:
            return False

        if cantidad <= 0 or producto.stock < cantidad:
            return False

        venta = Venta(usuario.identificacion, producto.codigo, cantidad)
        self._ventas.append(venta)
        producto.vender(cantidad)

        # Persistir ambas colecciones afectadas (ventas y productos)
        self.guardar_ventas()
        self.guardar_productos()
        return True

    def consultar_ventas_usuario(self, identificacion_usuario: str) -> list[Venta]:
        ventas_usuario = []
        for venta in self._ventas:
            if venta.usuario_id == identificacion_usuario:
                ventas_usuario.append(venta)
        return ventas_usuario