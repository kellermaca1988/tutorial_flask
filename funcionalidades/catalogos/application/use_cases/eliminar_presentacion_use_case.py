"""
Caso de uso para eliminar una presentación.
"""

from ...domain.repositories.presentacion_repository import PresentacionRepository
from ...domain.entities.presentacion_entity import NotFoundError


class EliminarPresentacionUseCase:
    """
    Caso de uso para eliminar una presentación.
    
    Este caso de uso maneja la lógica de negocio para eliminar una
    presentación, incluyendo validaciones y verificación de existencia.
    """
    
    def __init__(self, repository: PresentacionRepository):
        """
        Inicializa el caso de uso con el repository.
        
        Args:
            repository (PresentacionRepository): Repository para persistir datos
        """
        self.repository = repository
    
    def ejecutar(self, id: int) -> bool:
        """
        Ejecuta el caso de uso para eliminar una presentación.
        
        Args:
            id (int): ID de la presentación a eliminar
            
        Returns:
            bool: True si se eliminó correctamente
            
        Raises:
            NotFoundError: Si la presentación no existe
        """
        # Eliminar del repository
        resultado = self.repository.eliminar(id)
        
        if not resultado:
            raise NotFoundError(f"Presentación con ID {id} no encontrada")
        
        return resultado
