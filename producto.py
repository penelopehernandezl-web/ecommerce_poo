class Producto:

    def __init__(self, id_producto, nombre, categoria, precio):
        self.id_producto = id_producto
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def mostrar_info(self):

        print(f"ID: {self.id_producto} | "
              f"{self.nombre} | "
              f"{self.categoria} | "
              f"${self.precio}")