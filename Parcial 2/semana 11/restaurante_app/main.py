from servicios.restaurante import Restaurante

def main():
    restaurante = Restaurante()

    while True:
        print("\n--- SISTEMA RESTAURANTE ---")
        print("1. Registrar Usuario")
        print("2. Registrar Producto")
        print("3. Realizar Venta")
        print("4. Consultar Ventas de Usuario")
        print("5. Ver Inventario de Productos")
        print("6. Salir")
        
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            cedula = input("Identificación (Cédula): ")
            nombre = input("Nombre: ")
            correo = input("Correo: ")
            try:
                restaurante.registrar_usuario(cedula, nombre, correo)
                print("¡Usuario registrado con éxito!")
            except ValueError as e:
                print(f"Error: {e}")

        elif opcion == "2":
            codigo = input("Código de producto: ")
            nombre = input("Nombre del producto: ")
            try:
                precio = float(input("Precio: "))
                stock = int(input("Stock inicial: "))
                restaurante.registrar_producto(codigo, nombre, precio, stock)
                print("¡Producto registrado con éxito!")
            except ValueError as e:
                print(f"Error en los datos ingresados: {e}")

        elif opcion == "3":
            cedula = input("Identificación del usuario: ")
            codigo = input("Código del producto: ")
            try:
                cantidad = int(input("Cantidad a comprar: "))
                exito = restaurante.vender_producto(codigo, cedula, cantidad)
                if exito:
                    print("¡Venta realizada con éxito! Stock actualizado.")
                else:
                    print("Error: Verifique que el usuario y producto existan, o que haya stock suficiente.")
            except ValueError:
                print("La cantidad debe ser un número entero.")

        elif opcion == "4":
            cedula = input("Identificación del usuario a consultar: ")
            ventas = restaurante.consultar_ventas_usuario(cedula)
            if not ventas:
                print("No hay ventas registradas para este usuario.")
            else:
                print(f"\n--- Ventas del usuario {cedula} ---")
                for v in ventas:
                    prod = restaurante.buscar_producto(v.producto_codigo)
                    nombre_prod = prod.nombre if prod else "Desconocido"
                    print(f"- Producto: {v.producto_codigo} ({nombre_prod}) | Cantidad comprada: {v.cantidad}")

        elif opcion == "5":
            print("\n--- Inventario Actual ---")
            if not restaurante._productos:
                print("No hay productos registrados.")
            for p in restaurante._productos:
                print(f"Código: {p.codigo} | Nombre: {p.nombre} | Precio: ${p.precio} | Stock: {p.stock}")

        elif opcion == "6":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida. Intente de nuevo.")

if __name__ == "__main__":
    main()