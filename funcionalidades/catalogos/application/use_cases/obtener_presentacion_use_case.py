"""
Caso de uso para obtener una presentación por ID.
"""

from typing import Optional
from ...domain.entities.presentacion_entity import PresentacionEntity
from ...domain.repositories.presentacion_repository import PresentacionRepository


class ObtenerPresentacionUseCase:
    """
    Caso de uso para obtener una presentación por su ID.
    
    Este caso de uso maneja la lógica de negocio para obtener una
    presentación específica, incluyendo validaciones.
    """
    
    def __init__(self, repository: PresentacionRepository):
        """
        Inicializa el caso de uso con el repository.
        
        Args:
            repository (PresentacionRepository): Repository para acceder a datos
        """
        self.repository = repository
    
    def ejecutar(self, id: int) -> Optional[PresentacionEntity]:
        """
        Ejecuta el caso de uso para obtener una presentación por ID.
        
        Args:
            id (int): ID de la presentación a obtener
            
        Returns:
            Optional[PresentacionEntity]: La presentación encontrada o None
        """
        # Obtener del repository
        return self.repository.get_by_id(id)
