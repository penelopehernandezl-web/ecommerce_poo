from excepciones import ProductoNoEncontradoError


class Catalogo:

    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def listar_productos(self):

        if len(self.productos) == 0:
            print("No hay productos.")

        else:

            print("\n===== CATÁLOGO =====")

            for producto in self.productos:
                producto.mostrar_info()

    def buscar_producto_por_id(self, id_producto):

        for producto in self.productos:

            if producto.id_producto == id_producto:
                return producto

        raise ProductoNoEncontradoError(
            "Producto no encontrado."
        )

    def buscar_por_nombre_categoria(self, texto):

        encontrados = []

        for producto in self.productos:

            if (texto.lower() in producto.nombre.lower() or
                    texto.lower() in producto.categoria.lower()):

                encontrados.append(producto)

        return encontrados

    def actualizar_producto(
            self,
            id_producto,
            nuevo_nombre,
            nueva_categoria,
            nuevo_precio):

        producto = self.buscar_producto_por_id(id_producto)

        producto.nombre = nuevo_nombre
        producto.categoria = nueva_categoria
        producto.precio = nuevo_precio

        print("Producto actualizado.")

    def eliminar_producto(self, id_producto):

        producto = self.buscar_producto_por_id(id_producto)

        self.productos.remove(producto)

        print("Producto eliminado.")

    def guardar_catalogo(self):

        try:

            with open("catalogo.txt", "w") as archivo:

                for producto in self.productos:

                    linea = (
                        f"{producto.id_producto},"
                        f"{producto.nombre},"
                        f"{producto.categoria},"
                        f"{producto.precio}\n"
                    )

                    archivo.write(linea)

            print("Catálogo guardado.")

        except Exception as error:
            print("Error:", error)