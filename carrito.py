from datetime import datetime
from excepciones import CantidadInvalidaError


class Carrito:

    def __init__(self):
        self.items = []

    def agregar_producto(self, producto, cantidad):

        if cantidad <= 0:
            raise CantidadInvalidaError(
                "Cantidad inválida."
            )

        self.items.append((producto, cantidad))

        print("Producto agregado al carrito.")

    def ver_carrito(self):

        if len(self.items) == 0:
            print("El carrito está vacío.")
            return

        total = 0

        print("\n===== CARRITO =====")

        for producto, cantidad in self.items:

            subtotal = producto.precio * cantidad

            print(f"{producto.nombre} | "
                  f"Cantidad: {cantidad} | "
                  f"Subtotal: ${subtotal}")

            total += subtotal

        print(f"\nTOTAL: ${total}")

    def calcular_total(self):

        total = 0

        for producto, cantidad in self.items:
            total += producto.precio * cantidad

        return total

    def confirmar_compra(self):

        if len(self.items) == 0:
            print("El carrito está vacío.")
            return

        total = self.calcular_total()

        try:

            with open("ordenes.txt", "a") as archivo:

                archivo.write("\n===== ORDEN =====\n")
                archivo.write(f"Fecha: {datetime.now()}\n")

                for producto, cantidad in self.items:

                    subtotal = producto.precio * cantidad

                    archivo.write(
                        f"{producto.nombre} | "
                        f"Cantidad: {cantidad} | "
                        f"Subtotal: ${subtotal}\n"
                    )

                archivo.write(f"TOTAL: ${total}\n")

            print("Compra confirmada.")

            self.items.clear()

        except Exception as error:
            print("Error:", error)

        finally:
            print("Proceso finalizado.")