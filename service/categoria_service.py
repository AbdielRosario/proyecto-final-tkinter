from model.categoria import Categoria
from service.error_de_negocio import ErrorDeNegocio
from service._validaciones import (
    validar_descripcion,
    validar_nombre,
    validar_uuid,
)


class CategoriaService:
    def __init__(self, categoria_repository, producto_repository):
        self.categoria_repository = categoria_repository
        self.producto_repository = producto_repository

    def crear_categoria(self, nombre, descripcion=""):
        categoria = Categoria(
            validar_nombre(nombre),
            validar_descripcion(descripcion),
        )
        self.categoria_repository.agregar(categoria)
        return categoria

    def listar_categorias(self):
        return self.categoria_repository.listar()

    def obtener_categoria(self, categoria_id):
        categoria_id = validar_uuid(categoria_id, "la categoría")
        categoria = self.categoria_repository.obtener(categoria_id)
        if categoria is None:
            raise ErrorDeNegocio("No existe una categoría con ese identificador.")
        return categoria

    def actualizar_categoria(self, categoria_id, nombre, descripcion=""):
        categoria = self.obtener_categoria(categoria_id)
        nombre = validar_nombre(nombre)
        descripcion = validar_descripcion(descripcion)

        categoria.nombre = nombre
        categoria.descripcion = descripcion
        self.categoria_repository.actualizar(categoria)
        return categoria

    def eliminar_categoria(self, categoria_id):
        categoria = self.obtener_categoria(categoria_id)
        if self.producto_repository.listar_por_categoria(categoria.id):
            raise ErrorDeNegocio(
                "No se puede eliminar una categoría que tiene productos asociados."
            )
        self.categoria_repository.eliminar(categoria.id)
