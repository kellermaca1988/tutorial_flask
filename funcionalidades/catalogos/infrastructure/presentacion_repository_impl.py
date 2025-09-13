"""
Implementación concreta del repository de presentaciones usando SQLAlchemy.

Esta implementación utiliza SQLAlchemy para persistir los datos
de presentaciones en una base de datos.
"""

from typing import List, Optional
from ..domain.entities.presentacion_entity import PresentacionEntity
from ..domain.repositories.presentacion_repository import PresentacionRepository
from .presentacion_model import PresentacionModel
from ...core.infraestructura.database import db


class PresentacionRepositoryImpl(PresentacionRepository):
    """
    Implementación concreta del repository de presentaciones usando Flask-SQLAlchemy.
    
    Esta clase implementa la interfaz PresentacionRepository utilizando
    Flask-SQLAlchemy para la persistencia de datos.
    """
    
    def agregar(self, presentacion: PresentacionEntity) -> PresentacionEntity:
        """
        Agrega una nueva presentación al repositorio.
        
        Args:
            presentacion (PresentacionEntity): La presentación a agregar
            
        Returns:
            PresentacionEntity: La presentación agregada con su ID asignado
        """
        # Crear el modelo SQLAlchemy
        presentacion_model = PresentacionModel(
            nombre=presentacion.nombre,
            unidades=presentacion.unidades
        )
        
        # Persistir en la base de datos
        db.session.add(presentacion_model)
        db.session.commit()
        db.session.refresh(presentacion_model)
        
        # Retornar como entidad
        return PresentacionEntity(
            id=presentacion_model.id,
            nombre=presentacion_model.nombre,
            unidades=presentacion_model.unidades
        )
    
    def modificar(self, presentacion: PresentacionEntity) -> PresentacionEntity:
        """
        Modifica una presentación existente en el repositorio.
        
        Args:
            presentacion (PresentacionEntity): La presentación a modificar
            
        Returns:
            PresentacionEntity: La presentación modificada
        """
        # Buscar el modelo existente
        presentacion_model = PresentacionModel.query.filter_by(id=presentacion.id).first()
        
        if presentacion_model:
            # Actualizar los campos
            presentacion_model.nombre = presentacion.nombre
            presentacion_model.unidades = presentacion.unidades
            
            # Persistir cambios
            db.session.commit()
            db.session.refresh(presentacion_model)
            
            # Retornar como entidad
            return PresentacionEntity(
                id=presentacion_model.id,
                nombre=presentacion_model.nombre,
                unidades=presentacion_model.unidades
            )
        
        return presentacion
    
    def eliminar(self, id: int) -> bool:
        """
        Elimina una presentación del repositorio.
        
        Args:
            id (int): El ID de la presentación a eliminar
            
        Returns:
            bool: True si se eliminó correctamente, False si no se encontró
        """
        # Buscar el modelo
        presentacion_model = PresentacionModel.query.filter_by(id=id).first()
        
        if presentacion_model:
            # Eliminar de la base de datos
            db.session.delete(presentacion_model)
            db.session.commit()
            return True
        
        return False
    
    def listar(self) -> List[PresentacionEntity]:
        """
        Obtiene todas las presentaciones del repositorio.
        
        Returns:
            List[PresentacionEntity]: Lista de todas las presentaciones
        """
        # Obtener todos los modelos
        presentaciones_model = PresentacionModel.query.all()
        
        # Convertir a entidades
        return [
            PresentacionEntity(
                id=model.id,
                nombre=model.nombre,
                unidades=model.unidades
            )
            for model in presentaciones_model
        ]
    
    def get_by_id(self, id: int) -> Optional[PresentacionEntity]:
        """
        Obtiene una presentación por su ID.
        
        Args:
            id (int): El ID de la presentación a buscar
            
        Returns:
            Optional[PresentacionEntity]: La presentación encontrada o None si no existe
        """
        # Buscar el modelo
        presentacion_model = PresentacionModel.query.filter_by(id=id).first()
        
        if presentacion_model:
            # Retornar como entidad
            return PresentacionEntity(
                id=presentacion_model.id,
                nombre=presentacion_model.nombre,
                unidades=presentacion_model.unidades
            )
        
        return None
