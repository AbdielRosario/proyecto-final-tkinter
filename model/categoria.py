# Autor: Leybon Yariel Polanco Santana
import uuid


class Categoria:
    def __init__(self, nombre, descripcion=""):
        self.id = uuid.uuid4()
        self.nombre = nombre
        self.descripcion = descripcion