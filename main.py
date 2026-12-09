from repository.categoria_repository import CategoriaRepository
from repository.producto_repository import ProductoRepository
from service import CategoriaService, ProductoService
from ui import AppWindow


def main():
    categoria_repository = CategoriaRepository()
    producto_repository = ProductoRepository()
    servicio_categoria = CategoriaService(
        categoria_repository,
        producto_repository,
    )
    servicio_producto = ProductoService(
        producto_repository,
        categoria_repository,
    )

    app = AppWindow(servicio_producto, servicio_categoria)
    app.mainloop()


if __name__ == "__main__":
    main()
