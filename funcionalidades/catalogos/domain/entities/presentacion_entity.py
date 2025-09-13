"""
Entidad de Presentación para el módulo de catálogos.

Esta entidad representa una presentación de producto en el dominio de negocio,
contiene la información básica de cómo se presenta un producto (nombre y unidades).
"""

from dataclasses import dataclass
from typing import Optional

class BadRequestError(Exception):
    """
    Excepción para errores de validación de entidades.
    """
    pass


class NotFoundError(Exception):
    """
    Excepción para cuando no se encuentra un recurso.
    """
    pass


@dataclass
class PresentacionEntity:
    """
    Entidad que representa una presentación de producto.
    
    Una presentación define cómo se presenta un producto, incluyendo su nombre
    descriptivo y la cantidad de unidades que contiene.
    
    Attributes:
        id (Optional[int]): Identificador único de la presentación (opcional)
        nombre (str): Nombre descriptivo de la presentación
        unidades (int): Cantidad de unidades que contiene esta presentación
    """
    
    id: Optional[int]
    nombre: str
    unidades: int

    def __post_init__(self):
        if self.nombre is None:
            raise BadRequestError("El nombre de la presentación no puede ser None")
        if self.unidades is None:
            raise BadRequestError("La cantidad de unidades no puede ser None")
        if self.unidades <= 0:
            raise BadRequestError("La cantidad de unidades debe ser mayor a 0")
        if len(self.nombre.strip()) == 0:
            raise BadRequestError("El nombre de la presentación no puede ser vacío")