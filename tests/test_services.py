import unittest

from repository.categoria_repository import CategoriaRepository
from repository.producto_repository import ProductoRepository
from service import CategoriaService, ErrorDeNegocio, ProductoService


class ServicesTestCase(unittest.TestCase):
    def setUp(self):
        self.categoria_repository = CategoriaRepository()
        self.producto_repository = ProductoRepository()
        self.categoria_service = CategoriaService(
            self.categoria_repository,
            self.producto_repository,
        )
        self.producto_service = ProductoService(
            self.producto_repository,
            self.categoria_repository,
        )
        self.categoria = self.categoria_service.crear_categoria(
            "Electrónica",
            "Dispositivos",
        )


class CategoriaServiceTests(ServicesTestCase):
    def test_crud_categorias(self):
        nueva = self.categoria_service.crear_categoria(" Hogar ")
        self.assertEqual(nueva.nombre, "Hogar")
        self.assertEqual(nueva.descripcion, "")
        self.assertEqual(self.categoria_service.listar_categorias(), [self.categoria, nueva])
        self.assertIs(self.categoria_service.obtener_categoria(str(nueva.id)), nueva)

        actualizada = self.categoria_service.actualizar_categoria(
            nueva.id,
            " Cocina ",
            " Utensilios ",
        )
        self.assertEqual((actualizada.nombre, actualizada.descripcion), ("Cocina", "Utensilios"))

        self.categoria_service.eliminar_categoria(nueva.id)
        self.assertEqual(self.categoria_service.listar_categorias(), [self.categoria])

    def test_rechaza_nombre_vacio_y_categoria_inexistente(self):
        for nombre in ("", "  ", None):
            with self.subTest(nombre=nombre):
                with self.assertRaisesRegex(ErrorDeNegocio, "nombre es obligatorio"):
                    self.categoria_service.crear_categoria(nombre)

        with self.assertRaisesRegex(ErrorDeNegocio, "identificador de la categoría no es válido"):
            self.categoria_service.obtener_categoria("no-es-un-uuid")
        with self.assertRaisesRegex(ErrorDeNegocio, "No existe una categoría"):
            self.categoria_service.obtener_categoria("00000000-0000-0000-0000-000000000001")

    def test_no_elimina_categoria_con_productos(self):
        self.producto_service.crear_producto("Teclado", "12.5", "2", self.categoria.id)

        with self.assertRaisesRegex(ErrorDeNegocio, "productos asociados"):
            self.categoria_service.eliminar_categoria(self.categoria.id)

        self.assertIsNotNone(self.categoria_repository.obtener(self.categoria.id))


class ProductoServiceTests(ServicesTestCase):
    def test_crud_productos_filtrado_y_actualizacion_de_stock(self):
        producto = self.producto_service.crear_producto(
            " Teclado ",
            "12.50",
            "4",
            str(self.categoria.id),
        )
        self.assertEqual((producto.nombre, producto.precio, producto.stock), ("Teclado", 12.5, 4))
        self.assertEqual(self.producto_service.listar_productos(), [producto])
        self.assertEqual(self.producto_service.listar_por_categoria(self.categoria.id), [producto])
        self.assertIs(self.producto_service.obtener_producto(str(producto.id)), producto)

        actualizado = self.producto_service.actualizar_producto(
            producto.id,
            "Teclado inalámbrico",
            20,
            6,
            self.categoria.id,
        )
        self.assertEqual(
            (actualizado.nombre, actualizado.precio, actualizado.stock),
            ("Teclado inalámbrico", 20.0, 6),
        )

        self.producto_service.actualizar_stock(producto.id, "0")
        self.assertEqual(producto.stock, 0)
        self.producto_service.eliminar_producto(producto.id)
        self.assertEqual(self.producto_service.listar_productos(), [])

    def test_valida_campos_vacios_y_valores_negativos_o_invalidos(self):
        invalidos = [
            ("", 1, 1, self.categoria.id, "nombre es obligatorio"),
            ("Producto", "", 1, self.categoria.id, "precio es obligatorio"),
            ("Producto", "no-numérico", 1, self.categoria.id, "precio debe ser un número válido"),
            ("Producto", float("nan"), 1, self.categoria.id, "precio debe ser un número finito"),
            ("Producto", -1, 1, self.categoria.id, "precio no puede ser negativo"),
            ("Producto", 1, "", self.categoria.id, "stock es obligatorio"),
            ("Producto", 1, 1.5, self.categoria.id, "stock debe ser un número entero válido"),
            ("Producto", 1, -1, self.categoria.id, "stock no puede ser negativo"),
        ]
        for nombre, precio, stock, categoria_id, mensaje in invalidos:
            with self.subTest(nombre=nombre, precio=precio, stock=stock):
                with self.assertRaisesRegex(ErrorDeNegocio, mensaje):
                    self.producto_service.crear_producto(
                        nombre,
                        precio,
                        stock,
                        categoria_id,
                    )

        self.assertEqual(self.producto_service.listar_productos(), [])

    def test_exige_categoria_existente_al_crear_y_actualizar(self):
        categoria_id_inexistente = "00000000-0000-0000-0000-000000000001"

        with self.assertRaisesRegex(ErrorDeNegocio, "categoría indicada no existe"):
            self.producto_service.crear_producto("Producto", 1, 0, categoria_id_inexistente)

        producto = self.producto_service.crear_producto("Producto", 1, 0, self.categoria.id)
        with self.assertRaisesRegex(ErrorDeNegocio, "categoría indicada no existe"):
            self.producto_service.actualizar_producto(
                producto.id,
                "Otro producto",
                2,
                1,
                categoria_id_inexistente,
            )

        self.assertEqual((producto.nombre, producto.precio, producto.stock), ("Producto", 1.0, 0))

    def test_stock_negativo_no_modifica_producto(self):
        producto = self.producto_service.crear_producto("Producto", 1, 4, self.categoria.id)

        with self.assertRaisesRegex(ErrorDeNegocio, "stock no puede ser negativo"):
            self.producto_service.actualizar_stock(producto.id, -1)

        self.assertEqual(producto.stock, 4)

    def test_producto_inexistente_o_categoria_inexistente(self):
        producto_id_inexistente = "00000000-0000-0000-0000-000000000001"
        with self.assertRaisesRegex(ErrorDeNegocio, "No existe un producto"):
            self.producto_service.obtener_producto(producto_id_inexistente)

        with self.assertRaisesRegex(ErrorDeNegocio, "categoría indicada no existe"):
            self.producto_service.listar_por_categoria(producto_id_inexistente)


if __name__ == "__main__":
    unittest.main()
