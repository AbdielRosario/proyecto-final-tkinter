# Autor: Leybon Yariel Polanco Santana
class CategoriaRepository:
    def __init__(self):
        self.categorias = {}

    def agregar(self, categoria):
        self.categorias[categoria.id] = categoria

    def obtener(self, categoria_id):
        return self.categorias.get(categoria_id)

    def listar(self):
        return list(self.categorias.values())

    def actualizar(self, categoria):
        self.categorias[categoria.id] = categoria

    def eliminar(self, categoria_id):
        if categoria_id in self.categorias:
            del self.categorias[categoria_id]