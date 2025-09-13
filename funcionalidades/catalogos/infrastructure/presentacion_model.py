"""
Modelo SQLAlchemy para la entidad PresentacionEntity.

Este modelo representa la tabla de presentaciones en la base de datos
usando Flask-SQLAlchemy.
"""

from ...core.infraestructura.database import db


class PresentacionModel(db.Model):
    """
    Modelo SQLAlchemy para la tabla de presentaciones.
    
    Este modelo mapea la entidad PresentacionEntity a una tabla
    en la base de datos usando SQLAlchemy ORM.
    
    Attributes:
        id (int): Identificador único de la presentación (clave primaria)
        nombre (str): Nombre descriptivo de la presentación
        unidades (int): Cantidad de unidades que contiene esta presentación
    """
    
    __tablename__ = 'presentaciones'
    
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Column(db.String(255), nullable=False)
    unidades = db.Column(db.Integer, nullable=False)
    
    def __repr__(self):
        """Representación string del modelo."""
        return f"<PresentacionModel(id={self.id}, nombre='{self.nombre}', unidades={self.unidades})>"
