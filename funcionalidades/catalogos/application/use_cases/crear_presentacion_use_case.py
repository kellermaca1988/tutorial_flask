"""
Caso de uso para crear una nueva presentación.
"""

from typing import Optional
from ...domain.entities.presentacion_entity import PresentacionEntity
from ...domain.repositories.presentacion_repository import PresentacionRepository


class CrearPresentacionUseCase:
    """
    Caso de uso para crear una nueva presentación.
    
    Este caso de uso maneja la lógica de negocio para crear una nueva
    presentación, incluyendo validaciones y la interacción con el repository.
    """
    
    def __init__(self, repository: PresentacionRepository):
        """
        Inicializa el caso de uso con el repository.
        
        Args:
            repository (PresentacionRepository): Repository para persistir datos
        """
        self.repository = repository
    
    def ejecutar(self, nombre: str, unidades: int) -> PresentacionEntity:
        """
        Ejecuta el caso de uso para crear una nueva presentación.
        
        Args:
            nombre (str): Nombre de la presentación
            unidades (int): Cantidad de unidades
            
        Returns:
            PresentacionEntity: La presentación creada
        """
        # Crear la entidad
        presentacion = PresentacionEntity(
            id=None,  # Se asignará en el repository
            nombre=nombre,
            unidades=unidades
        )
        
        # Persistir en el repository
        return self.repository.agregar(presentacion)
