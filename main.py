from producto import Producto
from catalogo import Catalogo
from usuario import Admin, Cliente


class Tienda:

    def __init__(self):

        self.catalogo = Catalogo()

        # Productos iniciales
        self.catalogo.agregar_producto(
            Producto(1, "Notebook", "Tecnología", 450000)
        )

        self.catalogo.agregar_producto(
            Producto(2, "Mouse", "Tecnología", 15000)
        )

        self.catalogo.agregar_producto(
            Producto(3, "Polera", "Ropa", 12000)
        )

    def iniciar(self):

        while True:

            print("\n===== ECOMMERCE =====")
            print("1. ADMIN")
            print("2. CLIENTE")
            print("3. SALIR")

            opcion = input("Seleccione rol: ")

            if opcion == "1":

                nombre = input("Nombre admin: ")

                admin = Admin(nombre)

                admin.menu_admin(self.catalogo)

            elif opcion == "2":

                nombre = input("Nombre cliente: ")

                cliente = Cliente(nombre)

                cliente.menu_cliente(self.catalogo)

            elif opcion == "3":

                print("Gracias por usar el sistema.")
                break

            else:
                print("Opción inválida.")


tienda = Tienda()
tienda.iniciar()