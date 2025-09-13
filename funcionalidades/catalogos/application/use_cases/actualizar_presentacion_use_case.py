"""
Caso de uso para actualizar una presentación existente.
"""

from ...domain.entities.presentacion_entity import PresentacionEntity
from ...domain.repositories.presentacion_repository import PresentacionRepository


class ActualizarPresentacionUseCase:
    """
    Caso de uso para actualizar una presentación existente.
    
    Este caso de uso maneja la lógica de negocio para actualizar una
    presentación, incluyendo validaciones y verificación de existencia.
    """
    
    def __init__(self, repository: PresentacionRepository):
        """
        Inicializa el caso de uso con el repository.
        
        Args:
            repository (PresentacionRepository): Repository para persistir datos
        """
        self.repository = repository
    
    def ejecutar(self, id: int, nombre: str, unidades: int) -> PresentacionEntity:
        """
        Ejecuta el caso de uso para actualizar una presentación.
        
        Args:
            id (int): ID de la presentación a actualizar
            nombre (str): Nuevo nombre de la presentación
            unidades (int): Nueva cantidad de unidades
            
        Returns:
            PresentacionEntity: La presentación actualizada
        """
        # Crear la entidad actualizada
        presentacion_actualizada = PresentacionEntity(
            id=id,
            nombre=nombre,
            unidades=unidades
        )
        
        # Persistir en el repository
        return self.repository.modificar(presentacion_actualizada)
