"""
Caso de uso para listar todas las presentaciones.
"""

from typing import List
from ...domain.entities.presentacion_entity import PresentacionEntity
from ...domain.repositories.presentacion_repository import PresentacionRepository


class ListarPresentacionesUseCase:
    """
    Caso de uso para listar todas las presentaciones.
    
    Este caso de uso maneja la lógica de negocio para obtener
    todas las presentaciones disponibles.
    """
    
    def __init__(self, repository: PresentacionRepository):
        """
        Inicializa el caso de uso con el repository.
        
        Args:
            repository (PresentacionRepository): Repository para acceder a datos
        """
        self.repository = repository
    
    def ejecutar(self) -> List[PresentacionEntity]:
        """
        Ejecuta el caso de uso para listar todas las presentaciones.
        
        Returns:
            List[PresentacionEntity]: Lista de todas las presentaciones
        """
        # Obtener todas las presentaciones del repository
        return self.repository.listar()
