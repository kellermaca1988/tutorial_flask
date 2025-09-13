"""
Repository para la entidad PresentacionEntity.

Este repository define la interfaz para el acceso a datos de presentaciones,
siguiendo los principios de Clean Architecture.
"""

from abc import ABC, abstractmethod
from typing import List, Optional
from ..entities.presentacion_entity import PresentacionEntity


class PresentacionRepository(ABC):
    """
    Interfaz abstracta para el repository de presentaciones.
    
    Define los métodos que debe implementar cualquier repositorio
    que maneje datos de presentaciones, independientemente de la
    tecnología de persistencia utilizada.
    """
    
    @abstractmethod
    def agregar(self, presentacion: PresentacionEntity) -> PresentacionEntity:
        """
        Agrega una nueva presentación al repositorio.
        
        Args:
            presentacion (PresentacionEntity): La presentación a agregar
            
        Returns:
            PresentacionEntity: La presentación agregada con su ID asignado
        """
        pass
    
    @abstractmethod
    def modificar(self, presentacion: PresentacionEntity) -> PresentacionEntity:
        """
        Modifica una presentación existente en el repositorio.
        
        Args:
            presentacion (PresentacionEntity): La presentación a modificar
            
        Returns:
            PresentacionEntity: La presentación modificada
            
        Raises:
            ValueError: Si la presentación no existe
        """
        pass
    
    @abstractmethod
    def eliminar(self, id: int) -> bool:
        """
        Elimina una presentación del repositorio.
        
        Args:
            id (int): El ID de la presentación a eliminar
            
        Returns:
            bool: True si se eliminó correctamente, False si no se encontró
            
        Raises:
            ValueError: Si el ID no es válido
        """
        pass
    
    @abstractmethod
    def listar(self) -> List[PresentacionEntity]:
        """
        Obtiene todas las presentaciones del repositorio.
        
        Returns:
            List[PresentacionEntity]: Lista de todas las presentaciones
        """
        pass
    
    @abstractmethod
    def get_by_id(self, id: int) -> Optional[PresentacionEntity]:
        """
        Obtiene una presentación por su ID.
        
        Args:
            id (int): El ID de la presentación a buscar
            
        Returns:
            Optional[PresentacionEntity]: La presentación encontrada o None si no existe
        """
        pass
