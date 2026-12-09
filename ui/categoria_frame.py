import tkinter as tk
from tkinter import messagebox, ttk

from service import ErrorDeNegocio


class CategoriaFrame(ttk.Frame):
    def __init__(self, master, servicio_categoria):
        super().__init__(master, padding=12)
        self.servicio = servicio_categoria
        self._categoria_seleccionada_id = None

        self._crear_formulario()
        self._crear_tabla()
        self.refrescar()

    def _crear_formulario(self):
        formulario = ttk.LabelFrame(self, text="Datos de la categoría", padding=10)
        formulario.grid(row=0, column=0, sticky="ew", pady=(0, 12))
        formulario.columnconfigure(1, weight=1)

        self.nombre_var = tk.StringVar()
        self.descripcion_var = tk.StringVar()

        ttk.Label(formulario, text="Nombre:").grid(
            row=0, column=0, sticky="w", padx=(0, 6), pady=4
        )
        ttk.Entry(formulario, textvariable=self.nombre_var).grid(
            row=0, column=1, sticky="ew", pady=4
        )
        ttk.Label(formulario, text="Descripción:").grid(
            row=1, column=0, sticky="w", padx=(0, 6), pady=4
        )
        ttk.Entry(formulario, textvariable=self.descripcion_var).grid(
            row=1, column=1, sticky="ew", pady=4
        )

        acciones = ttk.Frame(formulario)
        acciones.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(8, 0))
        for columna in range(4):
            acciones.columnconfigure(columna, weight=1)
        ttk.Button(acciones, text="Crear", command=self.crear_categoria).grid(
            row=0, column=0, sticky="ew", padx=(0, 4)
        )
        ttk.Button(acciones, text="Actualizar", command=self.actualizar_categoria).grid(
            row=0, column=1, sticky="ew", padx=4
        )
        ttk.Button(acciones, text="Eliminar", command=self.eliminar_categoria).grid(
            row=0, column=2, sticky="ew", padx=4
        )
        ttk.Button(acciones, text="Limpiar", command=self.limpiar_campos).grid(
            row=0, column=3, sticky="ew", padx=(4, 0)
        )

    def _crear_tabla(self):
        tabla_frame = ttk.Frame(self)
        tabla_frame.grid(row=1, column=0, sticky="nsew")
        tabla_frame.rowconfigure(0, weight=1)
        tabla_frame.columnconfigure(0, weight=1)

        columnas = ("id", "nombre", "descripcion")
        self.tree = ttk.Treeview(tabla_frame, columns=columnas, show="headings")
        encabezados = {
            "id": "ID",
            "nombre": "Nombre",
            "descripcion": "Descripción",
        }
        anchos = {"id": 250, "nombre": 180, "descripcion": 320}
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
        self.tree.bind("<<TreeviewSelect>>", self._al_seleccionar_categoria)

        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)

    def refrescar(self):
        try:
            categorias = self.servicio.listar_categorias()
        except ErrorDeNegocio as error:
            messagebox.showerror("Error", str(error), parent=self)
            return False

        for item in self.tree.get_children():
            self.tree.delete(item)
        for categoria in categorias:
            self.tree.insert(
                "",
                "end",
                iid=str(categoria.id),
                values=(
                    str(categoria.id),
                    categoria.nombre,
                    categoria.descripcion,
                ),
            )

        if self._categoria_seleccionada_id in self.tree.get_children():
            self.tree.selection_set(self._categoria_seleccionada_id)
        else:
            self._categoria_seleccionada_id = None
        return True

    def crear_categoria(self):
        try:
            self.servicio.crear_categoria(
                self.nombre_var.get(),
                self.descripcion_var.get(),
            )
        except ErrorDeNegocio as error:
            messagebox.showerror("Error", str(error), parent=self)
            return

        self._finalizar_cambio("Categoría creada correctamente.")

    def actualizar_categoria(self):
        if self._categoria_seleccionada_id is None:
            messagebox.showerror(
                "Error",
                "Seleccione una categoría de la tabla para actualizarla.",
                parent=self,
            )
            return

        try:
            self.servicio.actualizar_categoria(
                self._categoria_seleccionada_id,
                self.nombre_var.get(),
                self.descripcion_var.get(),
            )
        except ErrorDeNegocio as error:
            messagebox.showerror("Error", str(error), parent=self)
            return

        self._finalizar_cambio("Categoría actualizada correctamente.")

    def eliminar_categoria(self):
        if self._categoria_seleccionada_id is None:
            messagebox.showerror(
                "Error",
                "Seleccione una categoría de la tabla para eliminarla.",
                parent=self,
            )
            return

        try:
            self.servicio.eliminar_categoria(self._categoria_seleccionada_id)
        except ErrorDeNegocio as error:
            messagebox.showerror("Error", str(error), parent=self)
            return

        self._finalizar_cambio("Categoría eliminada correctamente.")

    def limpiar_campos(self):
        self.nombre_var.set("")
        self.descripcion_var.set("")
        self._categoria_seleccionada_id = None
        seleccion = self.tree.selection()
        if seleccion:
            self.tree.selection_remove(*seleccion)

    def _al_seleccionar_categoria(self, _evento):
        seleccion = self.tree.selection()
        if not seleccion:
            return

        categoria_id = seleccion[0]
        try:
            categoria = self.servicio.obtener_categoria(categoria_id)
        except ErrorDeNegocio as error:
            self._categoria_seleccionada_id = None
            messagebox.showerror("Error", str(error), parent=self)
            return

        self._categoria_seleccionada_id = str(categoria.id)
        self.nombre_var.set(categoria.nombre)
        self.descripcion_var.set(categoria.descripcion)

    def _finalizar_cambio(self, mensaje):
        self._categoria_seleccionada_id = None
        refrescado = self.refrescar()
        self.limpiar_campos()
        if refrescado:
            messagebox.showinfo("Categorías", mensaje, parent=self)
