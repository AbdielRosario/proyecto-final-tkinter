from model.producto import Producto
from service.error_de_negocio import ErrorDeNegocio
from service._validaciones import (
    validar_nombre,
    validar_precio,
    validar_stock,
    validar_uuid,
)


class ProductoService:
    def __init__(self, producto_repository, categoria_repository):
        self.producto_repository = producto_repository
        self.categoria_repository = categoria_repository

    def crear_producto(self, nombre, precio, stock, categoria_id):
        nombre = validar_nombre(nombre)
        precio = validar_precio(precio)
        stock = validar_stock(stock)
        categoria_id = self._validar_categoria(categoria_id)

        producto = Producto(nombre, precio, stock, categoria_id)
        self.producto_repository.agregar(producto)
        return producto

    def listar_productos(self):
        return self.producto_repository.listar()

    def listar_por_categoria(self, categoria_id):
        categoria_id = self._validar_categoria(categoria_id)
        return self.producto_repository.listar_por_categoria(categoria_id)

    def obtener_producto(self, producto_id):
        producto_id = validar_uuid(producto_id, "el producto")
        producto = self.producto_repository.obtener(producto_id)
        if producto is None:
            raise ErrorDeNegocio("No existe un producto con ese identificador.")
        return producto

    def actualizar_producto(self, producto_id, nombre, precio, stock, categoria_id):
        producto = self.obtener_producto(producto_id)
        nombre = validar_nombre(nombre)
        precio = validar_precio(precio)
        stock = validar_stock(stock)
        categoria_id = self._validar_categoria(categoria_id)

        producto.nombre = nombre
        producto.precio = precio
        producto.stock = stock
        producto.categoria_id = categoria_id
        self.producto_repository.actualizar(producto)
        return producto

    def actualizar_stock(self, producto_id, stock):
        producto = self.obtener_producto(producto_id)
        producto.stock = validar_stock(stock)
        self.producto_repository.actualizar(producto)
        return producto

    def eliminar_producto(self, producto_id):
        producto = self.obtener_producto(producto_id)
        self.producto_repository.eliminar(producto.id)

    def _validar_categoria(self, categoria_id):
        categoria_id = validar_uuid(categoria_id, "la categoría")
        if self.categoria_repository.obtener(categoria_id) is None:
            raise ErrorDeNegocio("La categoría indicada no existe.")
        return categoria_id
