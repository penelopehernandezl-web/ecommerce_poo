from producto import Producto
from carrito import Carrito
from excepciones import (
    ProductoNoEncontradoError,
    CantidadInvalidaError
)


class Usuario:

    def __init__(self, nombre):
        self.nombre = nombre


class Admin(Usuario):

    def menu_admin(self, catalogo):

        while True:

            print("\n===== MENÚ ADMIN =====")
            print("1. Listar productos")
            print("2. Crear producto")
            print("3. Actualizar producto")
            print("4. Eliminar producto")
            print("5. Guardar catálogo")
            print("6. Salir")

            opcion = input("Seleccione: ")

            if opcion == "1":

                catalogo.listar_productos()

            elif opcion == "2":

                try:

                    id_producto = int(input("ID: "))
                    nombre = input("Nombre: ")
                    categoria = input("Categoría: ")
                    precio = float(input("Precio: "))

                    producto = Producto(
                        id_producto,
                        nombre,
                        categoria,
                        precio
                    )

                    catalogo.agregar_producto(producto)

                    print("Producto agregado.")

                except ValueError:
                    print("Datos inválidos.")

            elif opcion == "3":

                try:

                    id_producto = int(input("ID producto: "))

                    nuevo_nombre = input("Nuevo nombre: ")
                    nueva_categoria = input("Nueva categoría: ")
                    nuevo_precio = float(input("Nuevo precio: "))

                    catalogo.actualizar_producto(
                        id_producto,
                        nuevo_nombre,
                        nueva_categoria,
                        nuevo_precio
                    )

                except ProductoNoEncontradoError as error:
                    print(error)

            elif opcion == "4":

                try:

                    id_producto = int(input("ID producto: "))

                    catalogo.eliminar_producto(id_producto)

                except ProductoNoEncontradoError as error:
                    print(error)

            elif opcion == "5":

                catalogo.guardar_catalogo()

            elif opcion == "6":

                break

            else:
                print("Opción inválida.")


class Cliente(Usuario):

    def __init__(self, nombre):
        super().__init__(nombre)
        self.carrito = Carrito()

    def menu_cliente(self, catalogo):

        while True:

            print("\n===== MENÚ CLIENTE =====")
            print("1. Ver catálogo")
            print("2. Buscar producto")
            print("3. Agregar al carrito")
            print("4. Ver carrito")
            print("5. Confirmar compra")
            print("6. Salir")

            opcion = input("Seleccione: ")

            if opcion == "1":

                catalogo.listar_productos()

            elif opcion == "2":

                texto = input("Buscar: ")

                resultados = catalogo.buscar_por_nombre_categoria(
                    texto
                )

                for producto in resultados:
                    producto.mostrar_info()

            elif opcion == "3":

                try:

                    id_producto = int(input("ID producto: "))
                    cantidad = int(input("Cantidad: "))

                    producto = catalogo.buscar_producto_por_id(
                        id_producto
                    )

                    self.carrito.agregar_producto(
                        producto,
                        cantidad
                    )

                except ProductoNoEncontradoError as error:
                    print(error)

                except CantidadInvalidaError as error:
                    print(error)

                except ValueError:
                    print("Ingrese números válidos.")

            elif opcion == "4":

                self.carrito.ver_carrito()

            elif opcion == "5":

                self.carrito.confirmar_compra()

            elif opcion == "6":

                break

            else:
                print("Opción inválida.")