import math
from uuid import UUID

from .error_de_negocio import ErrorDeNegocio


def validar_nombre(nombre):
    if not isinstance(nombre, str) or not nombre.strip():
        raise ErrorDeNegocio("El nombre es obligatorio.")
    return nombre.strip()


def validar_descripcion(descripcion):
    if descripcion is None:
        return ""
    if not isinstance(descripcion, str):
        raise ErrorDeNegocio("La descripción debe ser texto.")
    return descripcion.strip()


def validar_uuid(valor, campo):
    try:
        return valor if isinstance(valor, UUID) else UUID(str(valor))
    except (AttributeError, TypeError, ValueError):
        raise ErrorDeNegocio(f"El identificador de {campo} no es válido.") from None


def validar_precio(precio):
    if precio is None or (isinstance(precio, str) and not precio.strip()):
        raise ErrorDeNegocio("El precio es obligatorio.")
    if isinstance(precio, bool):
        raise ErrorDeNegocio("El precio debe ser un número válido.")

    try:
        precio_validado = float(precio)
    except (OverflowError, TypeError, ValueError):
        raise ErrorDeNegocio("El precio debe ser un número válido.") from None

    if not math.isfinite(precio_validado):
        raise ErrorDeNegocio("El precio debe ser un número finito.")
    if precio_validado < 0:
        raise ErrorDeNegocio("El precio no puede ser negativo.")
    return precio_validado


def validar_stock(stock):
    if stock is None or (isinstance(stock, str) and not stock.strip()):
        raise ErrorDeNegocio("El stock es obligatorio.")
    if isinstance(stock, bool):
        raise ErrorDeNegocio("El stock debe ser un número entero válido.")

    try:
        stock_validado = int(stock)
    except (OverflowError, TypeError, ValueError):
        raise ErrorDeNegocio("El stock debe ser un número entero válido.") from None

    if not isinstance(stock, str) and stock_validado != stock:
        raise ErrorDeNegocio("El stock debe ser un número entero válido.")
    if stock_validado < 0:
        raise ErrorDeNegocio("El stock no puede ser negativo.")
    return stock_validado
