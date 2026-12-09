import tkinter as tk
from tkinter import ttk

from ui.categoria_frame import CategoriaFrame
from ui.producto_frame import ProductoFrame


class AppWindow(tk.Tk):
    def __init__(self, servicio_producto, servicio_categoria):
        super().__init__()
        self.title("Gestión de inventario")
        self.geometry("1000x650")
        self.minsize(760, 480)

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True)

        self.categoria_frame = CategoriaFrame(self.notebook, servicio_categoria)
        self.producto_frame = ProductoFrame(
            self.notebook,
            servicio_producto,
            servicio_categoria,
        )
        self.notebook.add(self.producto_frame, text="Productos")
        self.notebook.add(self.categoria_frame, text="Categorías")
