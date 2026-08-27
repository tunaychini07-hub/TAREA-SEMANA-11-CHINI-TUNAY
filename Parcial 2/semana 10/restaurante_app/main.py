from servicios.archivo_servicio import ArchivoServicio
from servicios.restaurante import Restaurante

def ejecutar_app():
    archivo = ArchivoServicio()
    restaurante = Restaurante()
    restaurante.establecer_productos(archivo.cargar_productos())

    while True:
        print("\n--- SISTEMA RESTAURANTE_APP ---")
        print("1. Registrar producto")
        print("2. Listar productos")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Salir")
        
        op = input("Seleccione una opción: ").strip()
        
        if op == "1":
            try:
                nombre = input("Nombre: ")
                precio = float(input("Precio: "))
                stock = int(input("Stock: "))
                if restaurante.registrar_producto(nombre, precio, stock):
                    archivo.guardar_productos(restaurante.listar_productos())
                    print("¡Producto registrado y guardado exitosamente!")
            except ValueError as e:
                print(f"Error: {e}")
            
        elif op == "2":
            productos = restaurante.listar_productos()
            if not productos:
                print("No hay productos registrados.")
            else:
                print("\n--- LISTA DE PRODUCTOS ---")
                for p in productos:
                    print(f"Nombre: {p.nombre} | Precio: ${p.precio:.2f} | Stock: {p.stock}")
                
        elif op == "3":
            try:
                nombre = input("Nombre del producto a actualizar: ")
                precio = float(input("Nuevo precio: "))
                stock = int(input("Nuevo stock: "))
                if restaurante.actualizar_producto(nombre, precio, stock):
                    archivo.guardar_productos(restaurante.listar_productos())
                    print("¡Producto actualizado exitosamente!")
                else:
                    print("Producto no encontrado.")
            except ValueError as e:
                print(f"Error: {e}")
                
        elif op == "4":
            nombre = input("Nombre del producto a eliminar: ")
            if restaurante.eliminar_producto(nombre):
                archivo.guardar_productos(restaurante.listar_productos())
                print("¡Producto eliminado exitosamente!")
            else:
                print("Producto no encontrado.")
                
        elif op == "5":
            print("Saliendo de la aplicación...")
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    ejecutar_app()