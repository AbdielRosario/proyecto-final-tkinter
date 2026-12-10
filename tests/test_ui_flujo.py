import tkinter as tk
import unittest
from unittest.mock import patch

from repository.categoria_repository import CategoriaRepository
from repository.producto_repository import ProductoRepository
from service import CategoriaService, ProductoService
from ui import AppWindow


class FlujoVentanaTests(unittest.TestCase):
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
        try:
            self.app = AppWindow(self.servicio_producto, self.servicio_categoria)
        except tk.TclError as error:
            self.skipTest("Tkinter necesita un entorno gráfico: {}".format(error))
        self.app.withdraw()
        self.app.update()

    def tearDown(self):
        if hasattr(self, "app"):
            self.app.destroy()

    def test_categoria_producto_filtro_stock_y_eliminacion_desde_ventana(self):
        with (
            patch("ui.categoria_frame.messagebox.showinfo"),
            patch("ui.categoria_frame.messagebox.showerror") as error_categoria,
            patch("ui.producto_frame.messagebox.showinfo"),
            patch("ui.producto_frame.messagebox.showerror") as error_producto,
        ):
            categoria_frame = self.app.categoria_frame
            categoria_frame.nombre_var.set("Accesorios")
            categoria_frame.descripcion_var.set("Periféricos")
            categoria_frame.crear_categoria()
            categoria = self.servicio_categoria.listar_categorias()[0]

            self.app.notebook.select(categoria_frame)
            self.app.update()
            self.app.notebook.select(self.app.producto_frame)
            self.app.update()

            producto_frame = self.app.producto_frame
            self.assertIn("Accesorios", producto_frame.categoria_combo["values"])
            producto_frame.categoria_combo.current(0)
            producto_frame.nombre_var.set("Teclado")
            producto_frame.precio_var.set("25.50")
            producto_frame.stock_var.set("3")
            producto_frame.crear_producto()
            producto = self.servicio_producto.listar_productos()[0]

            producto_frame.categoria_combo.current(0)
            producto_frame.mostrar_por_categoria()
            self.assertEqual(
                producto_frame.tree.get_children(),
                (str(producto.id),),
            )

            producto_frame.tree.selection_set(str(producto.id))
            self.app.update()
            producto_frame.stock_var.set("8")
            producto_frame.actualizar_producto()
            self.assertEqual(producto.stock, 8)

            producto_frame.tree.selection_set(str(producto.id))
            self.app.update()
            producto_frame.eliminar_producto()
            self.assertEqual(self.servicio_producto.listar_productos(), [])

            categoria_frame.tree.selection_set(str(categoria.id))
            self.app.update()
            categoria_frame.eliminar_categoria()
            self.assertEqual(self.servicio_categoria.listar_categorias(), [])

            error_categoria.assert_not_called()
            error_producto.assert_not_called()


if __name__ == "__main__":
    unittest.main()
