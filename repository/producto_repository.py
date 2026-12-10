# Autor: Leybon Yariel Polanco Santana
class ProductoRepository:
    def __init__(self):
        self.productos = {}

    def agregar(self, producto):
        self.productos[producto.id] = producto

    def obtener(self, producto_id):
        return self.productos.get(producto_id)

    def listar(self):
        return list(self.productos.values())

    def listar_por_categoria(self, categoria_id):
        resultado = []
        for producto in self.productos.values():
            if producto.categoria_id == categoria_id:
                resultado.append(producto)
        return resultado

    def actualizar(self, producto):
        self.productos[producto.id] = producto

    def eliminar(self, producto_id):
        if producto_id in self.productos:
            del self.productos[producto_id]