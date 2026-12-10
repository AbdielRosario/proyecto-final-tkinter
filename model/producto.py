# Autor: Leybon Yariel Polanco Santana
import uuid


class Producto:
    def __init__(self, nombre, precio, stock, categoria_id):
        self.id = uuid.uuid4()
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
        self.categoria_id = categoria_id        