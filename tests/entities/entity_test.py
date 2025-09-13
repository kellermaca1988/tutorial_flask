import pytest
import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from funcionalidades.catalogos.domain.entities.presentacion_entity import PresentacionEntity, BadRequestError, NotFoundError


def test_presentacion_entity_creation():
    """Test creating a valid presentacion entity"""
    presentacion = PresentacionEntity(
        id=1,
        nombre="Presentación 1",
        unidades=10
    )
    assert presentacion.id == 1
    assert presentacion.nombre == "Presentación 1"
    assert presentacion.unidades == 10


