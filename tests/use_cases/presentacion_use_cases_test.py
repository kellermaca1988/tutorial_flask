import pytest
import sys
import os
from unittest.mock import Mock, MagicMock

# Add the project root to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from funcionalidades.catalogos.domain.entities.presentacion_entity import PresentacionEntity, BadRequestError, NotFoundError
from funcionalidades.catalogos.domain.repositories.presentacion_repository import PresentacionRepository
from funcionalidades.catalogos.application.use_cases.crear_presentacion_use_case import CrearPresentacionUseCase
from funcionalidades.catalogos.application.use_cases.listar_presentaciones_use_case import ListarPresentacionesUseCase
from funcionalidades.catalogos.application.use_cases.obtener_presentacion_use_case import ObtenerPresentacionUseCase
from funcionalidades.catalogos.application.use_cases.actualizar_presentacion_use_case import ActualizarPresentacionUseCase
from funcionalidades.catalogos.application.use_cases.eliminar_presentacion_use_case import EliminarPresentacionUseCase


class TestCrearPresentacionUseCase:
    """Tests para el caso de uso CrearPresentacionUseCase"""
    
    def test_crear_presentacion_exitoso(self):
        """Test crear presentación con datos válidos"""
        # Arrange
        mock_repository = Mock(spec=PresentacionRepository)
        expected_presentacion = PresentacionEntity(id=1, nombre="Test Presentación", unidades=10)
        mock_repository.agregar.return_value = expected_presentacion
        
        use_case = CrearPresentacionUseCase(mock_repository)
        
        # Act
        result = use_case.ejecutar("Test Presentación", 10)
        
        # Assert
        assert result == expected_presentacion
        mock_repository.agregar.assert_called_once()
        called_presentacion = mock_repository.agregar.call_args[0][0]
        assert called_presentacion.nombre == "Test Presentación"
        assert called_presentacion.unidades == 10
        assert called_presentacion.id is None
    
    def test_crear_presentacion_con_datos_invalidos(self):
        """Test crear presentación con datos inválidos debe lanzar excepción"""
        # Arrange
        mock_repository = Mock(spec=PresentacionRepository)
        use_case = CrearPresentacionUseCase(mock_repository)
        
        # Act & Assert
        with pytest.raises(BadRequestError):
            use_case.ejecutar("", 10)  # Nombre vacío
        
        with pytest.raises(BadRequestError):
            use_case.ejecutar("Test", -5)  # Unidades negativas
        
        with pytest.raises(BadRequestError):
            use_case.ejecutar("Test", 0)  # Unidades cero


class TestListarPresentacionesUseCase:
    """Tests para el caso de uso ListarPresentacionesUseCase"""
    
    def test_listar_presentaciones_exitoso(self):
        """Test listar presentaciones cuando hay datos"""
        # Arrange
        mock_repository = Mock(spec=PresentacionRepository)
        expected_presentaciones = [
            PresentacionEntity(id=1, nombre="Presentación 1", unidades=10),
            PresentacionEntity(id=2, nombre="Presentación 2", unidades=20)
        ]
        mock_repository.listar.return_value = expected_presentaciones
        
        use_case = ListarPresentacionesUseCase(mock_repository)
        
        # Act
        result = use_case.ejecutar()
        
        # Assert
        assert result == expected_presentaciones
        assert len(result) == 2
        mock_repository.listar.assert_called_once()
    
    def test_listar_presentaciones_vacio(self):
        """Test listar presentaciones cuando no hay datos"""
        # Arrange
        mock_repository = Mock(spec=PresentacionRepository)
        mock_repository.listar.return_value = []
        
        use_case = ListarPresentacionesUseCase(mock_repository)
        
        # Act
        result = use_case.ejecutar()
        
        # Assert
        assert result == []
        assert len(result) == 0
        mock_repository.listar.assert_called_once()


class TestObtenerPresentacionUseCase:
    """Tests para el caso de uso ObtenerPresentacionUseCase"""
    
    def test_obtener_presentacion_existente(self):
        """Test obtener presentación que existe"""
        # Arrange
        mock_repository = Mock(spec=PresentacionRepository)
        expected_presentacion = PresentacionEntity(id=1, nombre="Test Presentación", unidades=10)
        mock_repository.get_by_id.return_value = expected_presentacion
        
        use_case = ObtenerPresentacionUseCase(mock_repository)
        
        # Act
        result = use_case.ejecutar(1)
        
        # Assert
        assert result == expected_presentacion
        mock_repository.get_by_id.assert_called_once_with(1)
    
    def test_obtener_presentacion_no_existente(self):
        """Test obtener presentación que no existe"""
        # Arrange
        mock_repository = Mock(spec=PresentacionRepository)
        mock_repository.get_by_id.return_value = None
        
        use_case = ObtenerPresentacionUseCase(mock_repository)
        
        # Act
        result = use_case.ejecutar(999)
        
        # Assert
        assert result is None
        mock_repository.get_by_id.assert_called_once_with(999)


class TestActualizarPresentacionUseCase:
    """Tests para el caso de uso ActualizarPresentacionUseCase"""
    
    def test_actualizar_presentacion_exitoso(self):
        """Test actualizar presentación con datos válidos"""
        # Arrange
        mock_repository = Mock(spec=PresentacionRepository)
        expected_presentacion = PresentacionEntity(id=1, nombre="Presentación Actualizada", unidades=15)
        mock_repository.modificar.return_value = expected_presentacion
        
        use_case = ActualizarPresentacionUseCase(mock_repository)
        
        # Act
        result = use_case.ejecutar(1, "Presentación Actualizada", 15)
        
        # Assert
        assert result == expected_presentacion
        mock_repository.modificar.assert_called_once()
        called_presentacion = mock_repository.modificar.call_args[0][0]
        assert called_presentacion.id == 1
        assert called_presentacion.nombre == "Presentación Actualizada"
        assert called_presentacion.unidades == 15
    
    def test_actualizar_presentacion_con_datos_invalidos(self):
        """Test actualizar presentación con datos inválidos debe lanzar excepción"""
        # Arrange
        mock_repository = Mock(spec=PresentacionRepository)
        use_case = ActualizarPresentacionUseCase(mock_repository)
        
        # Act & Assert
        with pytest.raises(BadRequestError):
            use_case.ejecutar(1, "", 10)  # Nombre vacío
        
        with pytest.raises(BadRequestError):
            use_case.ejecutar(1, "Test", -5)  # Unidades negativas
        
        with pytest.raises(BadRequestError):
            use_case.ejecutar(1, "Test", 0)  # Unidades cero


class TestEliminarPresentacionUseCase:
    """Tests para el caso de uso EliminarPresentacionUseCase"""
    
    def test_eliminar_presentacion_existente(self):
        """Test eliminar presentación que existe"""
        # Arrange
        mock_repository = Mock(spec=PresentacionRepository)
        mock_repository.eliminar.return_value = True
        
        use_case = EliminarPresentacionUseCase(mock_repository)
        
        # Act
        result = use_case.ejecutar(1)
        
        # Assert
        assert result is True
        mock_repository.eliminar.assert_called_once_with(1)
    
    def test_eliminar_presentacion_no_existente(self):
        """Test eliminar presentación que no existe debe lanzar NotFoundError"""
        # Arrange
        mock_repository = Mock(spec=PresentacionRepository)
        mock_repository.eliminar.return_value = False
        
        use_case = EliminarPresentacionUseCase(mock_repository)
        
        # Act & Assert
        with pytest.raises(NotFoundError) as exc_info:
            use_case.ejecutar(999)
        
        assert "Presentación con ID 999 no encontrada" in str(exc_info.value)
        mock_repository.eliminar.assert_called_once_with(999)
