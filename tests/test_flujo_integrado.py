import unittest

from repository.categoria_repository import CategoriaRepository
from repository.producto_repository import ProductoRepository
from service import CategoriaService, ErrorDeNegocio, ProductoService


class FlujoIntegradoTests(unittest.TestCase):
    def setUp(self):
        self.categoria_repository = CategoriaRepository()
        self.producto_repository = ProductoRepository()
        self.servicio_categoria = CategoriaService(
            self.categoria_repository,
            self.producto_repository,
        )
        self.servicio_producto = ProductoService(
            self.producto_repository,
            self.categoria_repository,
        )

    def test_flujo_categoria_producto_y_regla_de_eliminacion(self):
        categoria = self.servicio_categoria.crear_categoria(
            "Electrónica",
            "Accesorios y dispositivos",
        )
        producto = self.servicio_producto.crear_producto(
            "Teclado",
            "49.99",
            "5",
            str(categoria.id),
        )

        self.assertEqual(
            self.servicio_producto.listar_por_categoria(categoria.id),
            [producto],
        )
        with self.assertRaisesRegex(ErrorDeNegocio, "productos asociados"):
            self.servicio_categoria.eliminar_categoria(categoria.id)

        producto_actualizado = self.servicio_producto.actualizar_producto(
            producto.id,
            "Teclado mecánico",
            "59.99",
            "3",
            categoria.id,
        )
        self.assertEqual(producto_actualizado.nombre, "Teclado mecánico")
        self.assertEqual(producto_actualizado.stock, 3)

        self.servicio_producto.eliminar_producto(producto.id)
        self.servicio_categoria.eliminar_categoria(categoria.id)
        self.assertEqual(self.servicio_producto.listar_productos(), [])
        self.assertEqual(self.servicio_categoria.listar_categorias(), [])


if __name__ == "__main__":
    unittest.main()
