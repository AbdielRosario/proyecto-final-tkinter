import tkinter as tk
from tkinter import messagebox, ttk

from service import ErrorDeNegocio


class ProductoFrame(ttk.Frame):
    def __init__(self, master, servicio_producto, servicio_categoria):
        super().__init__(master, padding=12)
        self.servicio = servicio_producto
        self.servicio_categoria = servicio_categoria
        self._categorias = []
        self._categoria_filtro_id = None
        self._producto_seleccionado_id = None
        self._categorias_por_id = {}

        self._crear_formulario()
        self._crear_tabla()
        self.refrescar()

    def _crear_formulario(self):
        formulario = ttk.LabelFrame(self, text="Datos del producto", padding=10)
        formulario.grid(row=0, column=0, sticky="ew", pady=(0, 12))
        formulario.columnconfigure(1, weight=1)
        formulario.columnconfigure(3, weight=1)

        self.nombre_var = tk.StringVar()
        self.precio_var = tk.StringVar()
        self.stock_var = tk.StringVar()

        ttk.Label(formulario, text="Nombre:").grid(
            row=0, column=0, sticky="w", padx=(0, 6), pady=4
        )
        ttk.Entry(formulario, textvariable=self.nombre_var).grid(
            row=0, column=1, sticky="ew", padx=(0, 14), pady=4
        )
        ttk.Label(formulario, text="Precio:").grid(
            row=0, column=2, sticky="w", padx=(0, 6), pady=4
        )
        ttk.Entry(formulario, textvariable=self.precio_var).grid(
            row=0, column=3, sticky="ew", pady=4
        )
        ttk.Label(formulario, text="Stock:").grid(
            row=1, column=0, sticky="w", padx=(0, 6), pady=4
        )
        ttk.Entry(formulario, textvariable=self.stock_var).grid(
            row=1, column=1, sticky="ew", padx=(0, 14), pady=4
        )
        ttk.Label(formulario, text="Categoría:").grid(
            row=1, column=2, sticky="w", padx=(0, 6), pady=4
        )
        self.categoria_combo = ttk.Combobox(formulario, state="readonly")
        self.categoria_combo.grid(row=1, column=3, sticky="ew", pady=4)

        acciones = ttk.Frame(formulario)
        acciones.grid(row=2, column=0, columnspan=4, sticky="ew", pady=(8, 0))
        for column in range(6):
            acciones.columnconfigure(column, weight=1)
        ttk.Button(acciones, text="Crear", command=self.crear_producto).grid(
            row=0, column=0, sticky="ew", padx=(0, 4)
        )
        ttk.Button(acciones, text="Actualizar", command=self.actualizar_producto).grid(
            row=0, column=1, sticky="ew", padx=4
        )
        ttk.Button(acciones, text="Eliminar", command=self.eliminar_producto).grid(
            row=0, column=2, sticky="ew", padx=4
        )
        ttk.Button(acciones, text="Limpiar", command=self.limpiar_campos).grid(
            row=0, column=3, sticky="ew", padx=4
        )
        ttk.Button(
            acciones,
            text="Filtrar por categoría",
            command=self.mostrar_por_categoria,
        ).grid(row=0, column=4, sticky="ew", padx=4)
        ttk.Button(acciones, text="Mostrar todos", command=self.mostrar_todos).grid(
            row=0, column=5, sticky="ew", padx=(4, 0)
        )

    def _crear_tabla(self):
        tabla_frame = ttk.Frame(self)
        tabla_frame.grid(row=1, column=0, sticky="nsew")
        tabla_frame.rowconfigure(0, weight=1)
        tabla_frame.columnconfigure(0, weight=1)

        columnas = ("id", "nombre", "precio", "stock", "categoria")
        self.tree = ttk.Treeview(
            tabla_frame,
            columns=columnas,
            show="headings",
            selectmode="browse",
        )
        encabezados = {
            "id": "ID",
            "nombre": "Nombre",
            "precio": "Precio",
            "stock": "Stock",
            "categoria": "Categoría",
        }
        anchos = {"id": 250, "nombre": 180, "precio": 100, "stock": 80, "categoria": 160}
        for columna in columnas:
            self.tree.heading(columna, text=encabezados[columna])
            self.tree.column(columna, width=anchos[columna], anchor="w")

        scrollbar_y = ttk.Scrollbar(
            tabla_frame,
            orient="vertical",
            command=self.tree.yview,
        )
        scrollbar_x = ttk.Scrollbar(
            tabla_frame,
            orient="horizontal",
            command=self.tree.xview,
        )
        self.tree.configure(
            yscrollcommand=scrollbar_y.set,
            xscrollcommand=scrollbar_x.set,
        )
        self.tree.grid(row=0, column=0, sticky="nsew")
        scrollbar_y.grid(row=0, column=1, sticky="ns")
        scrollbar_x.grid(row=1, column=0, sticky="ew")
        self.tree.bind("<<TreeviewSelect>>", self._al_seleccionar_producto)

        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)

    def refrescar(self):
        categoria_id_seleccionada = self._categoria_seleccionada_id()
        try:
            categorias = self.servicio_categoria.listar_categorias()
            if self._categoria_filtro_id is None:
                productos = self.servicio.listar_productos()
            else:
                productos = self.servicio.listar_por_categoria(
                    self._categoria_filtro_id
                )
        except ErrorDeNegocio as error:
            messagebox.showerror("Error", str(error), parent=self)
            return False

        self._categorias = categorias
        self._categorias_por_id = {
            str(categoria.id): categoria for categoria in self._categorias
        }
        self.categoria_combo["values"] = tuple(
            categoria.nombre for categoria in self._categorias
        )
        self.categoria_combo.set("")
        if categoria_id_seleccionada is not None:
            for indice, categoria in enumerate(self._categorias):
                if str(categoria.id) == categoria_id_seleccionada:
                    self.categoria_combo.current(indice)
                    break

        for item in self.tree.get_children():
            self.tree.delete(item)
        for producto in productos:
            categoria = self._categorias_por_id.get(str(producto.categoria_id))
            nombre_categoria = categoria.nombre if categoria else "Categoría no disponible"
            self.tree.insert(
                "",
                "end",
                iid=str(producto.id),
                values=(
                    str(producto.id),
                    producto.nombre,
                    f"{producto.precio:.2f}",
                    producto.stock,
                    nombre_categoria,
                ),
            )
        return True

    def crear_producto(self):
        categoria_id = self._categoria_seleccionada_id()
        if categoria_id is None:
            messagebox.showerror("Error", "Seleccione una categoría.", parent=self)
            return

        try:
            self.servicio.crear_producto(
                self.nombre_var.get(),
                self.precio_var.get(),
                self.stock_var.get(),
                categoria_id,
            )
        except ErrorDeNegocio as error:
            messagebox.showerror("Error", str(error), parent=self)
            return

        self._finalizar_cambio("Producto creado correctamente.")

    def actualizar_producto(self):
        if self._producto_seleccionado_id is None:
            messagebox.showerror(
                "Error",
                "Seleccione un producto de la tabla para actualizarlo.",
                parent=self,
            )
            return
        categoria_id = self._categoria_seleccionada_id()
        if categoria_id is None:
            messagebox.showerror("Error", "Seleccione una categoría.", parent=self)
            return

        try:
            self.servicio.actualizar_producto(
                self._producto_seleccionado_id,
                self.nombre_var.get(),
                self.precio_var.get(),
                self.stock_var.get(),
                categoria_id,
            )
        except ErrorDeNegocio as error:
            messagebox.showerror("Error", str(error), parent=self)
            return

        self._finalizar_cambio("Producto actualizado correctamente.")

    def eliminar_producto(self):
        if self._producto_seleccionado_id is None:
            messagebox.showerror(
                "Error",
                "Seleccione un producto de la tabla para eliminarlo.",
                parent=self,
            )
            return

        try:
            self.servicio.eliminar_producto(self._producto_seleccionado_id)
        except ErrorDeNegocio as error:
            messagebox.showerror("Error", str(error), parent=self)
            return

        self._finalizar_cambio("Producto eliminado correctamente.")

    def mostrar_por_categoria(self):
        categoria_id = self._categoria_seleccionada_id()
        if categoria_id is None:
            messagebox.showerror("Error", "Seleccione una categoría.", parent=self)
            return
        self._categoria_filtro_id = categoria_id
        self.refrescar()

    def mostrar_todos(self):
        self._categoria_filtro_id = None
        self.refrescar()

    def limpiar_campos(self):
        self.nombre_var.set("")
        self.precio_var.set("")
        self.stock_var.set("")
        self.categoria_combo.set("")
        self._producto_seleccionado_id = None
        seleccion = self.tree.selection()
        if seleccion:
            self.tree.selection_remove(*seleccion)

    def _categoria_seleccionada_id(self):
        indice = self.categoria_combo.current()
        if indice < 0 or indice >= len(self._categorias):
            return None
        return str(self._categorias[indice].id)

    def _al_seleccionar_producto(self, _evento):
        seleccion = self.tree.selection()
        if not seleccion:
            return
        producto_id = seleccion[0]
        try:
            producto = self.servicio.obtener_producto(producto_id)
        except ErrorDeNegocio as error:
            self._producto_seleccionado_id = None
            messagebox.showerror("Error", str(error), parent=self)
            return

        self._producto_seleccionado_id = str(producto.id)
        self.nombre_var.set(producto.nombre)
        self.precio_var.set(str(producto.precio))
        self.stock_var.set(str(producto.stock))
        for indice, categoria in enumerate(self._categorias):
            if categoria.id == producto.categoria_id:
                self.categoria_combo.current(indice)
                break

    def _finalizar_cambio(self, mensaje):
        self._categoria_filtro_id = None
        self._producto_seleccionado_id = None
        refrescado = self.refrescar()
        self.limpiar_campos()
        if refrescado:
            messagebox.showinfo("Productos", mensaje, parent=self)
