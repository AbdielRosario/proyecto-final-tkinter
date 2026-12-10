# Proyecto final: gestión de inventario con Tkinter

Aplicación de escritorio para administrar productos y categorías. Los datos se
guardan en memoria y se pierden al cerrar el programa.

## Requisitos

- Python 3.
- Tkinter, incluido normalmente con la instalación estándar de Python.

## Ejecutar

Desde la carpeta del proyecto:

```powershell
python main.py
```

La ventana permite administrar productos y categorías desde pestañas. Para
crear un producto, primero crea una categoría y selecciónala en el formulario
de Productos.

## Pruebas

```powershell
python -m unittest discover -s tests -v
```

## Estructura

- `model/`: entidades `Producto` y `Categoria`, identificadas con UUID.
- `repository/`: almacenamiento en memoria mediante diccionarios.
- `service/`: validaciones, reglas de negocio y errores de dominio.
- `ui/`: interfaz Tkinter, frames y ventana principal con `ttk.Notebook`.
- `main.py`: construcción de repositorios y servicios e inyección en la UI.
- `tests/`: pruebas de servicios, flujo integrado y recorrido de la interfaz
  (esta última requiere un entorno gráfico disponible).

La interfaz recibe los servicios por constructor. Las capas de modelo,
repositorio y negocio no dependen de Tkinter. Al volver a la pestaña Productos,
la lista de categorías se actualiza para reflejar los cambios hechos en la otra
pestaña.

## Equipo

- Integrante 1: modelo y repositorios.
- Integrante 2: servicios y reglas de negocio.
- Integrante 3: interfaz de productos.
- Integración y entrega: pestañas, interfaz de categorías, punto de entrada,
  pruebas y documentación.

espero que todo este bien
