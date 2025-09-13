"""
Controlador para la funcionalidad de presentaciones.

Este controlador maneja las rutas HTTP para las operaciones CRUD
de presentaciones usando Flask Blueprint.
"""

from flask import Blueprint, request, jsonify
from ...application.use_cases.crear_presentacion_use_case import CrearPresentacionUseCase
from ...application.use_cases.obtener_presentacion_use_case import ObtenerPresentacionUseCase
from ...application.use_cases.listar_presentaciones_use_case import ListarPresentacionesUseCase
from ...application.use_cases.actualizar_presentacion_use_case import ActualizarPresentacionUseCase
from ...application.use_cases.eliminar_presentacion_use_case import EliminarPresentacionUseCase
from ...infrastructure.presentacion_repository_impl import PresentacionRepositoryImpl
from ....core.infraestructura.database import db
from ...domain.entities.presentacion_entity import PresentacionEntity
from ...domain.entities.presentacion_entity import BadRequestError

# Crear Blueprint para presentaciones
presentacion_bp = Blueprint('presentaciones', __name__, url_prefix='/api/presentaciones')

# Inicializar repository
repository = PresentacionRepositoryImpl()

# Inicializar use cases
crear_use_case = CrearPresentacionUseCase(repository)
obtener_use_case = ObtenerPresentacionUseCase(repository)
listar_use_case = ListarPresentacionesUseCase(repository)
actualizar_use_case = ActualizarPresentacionUseCase(repository)
eliminar_use_case = EliminarPresentacionUseCase(repository)


@presentacion_bp.route('/', methods=['POST'])
def crear_presentacion():
    """
    Crea una nueva presentación.
    
    Body JSON:
    {
        "nombre": "string",
        "unidades": int
    }
    """
    try:
        data = request.get_json()
        
        presentacion = PresentacionEntity(
            id=None,
            nombre=data['nombre'],
            unidades=data['unidades']
        )
        
        presentacion = crear_use_case.ejecutar(
            nombre=data['nombre'],
            unidades=data['unidades']
        )
        
        return jsonify({
            'id': presentacion.id,
            'nombre': presentacion.nombre,
            'unidades': presentacion.unidades
        }), 201
        
    except BadRequestError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@presentacion_bp.route('/<int:presentacion_id>', methods=['GET'])
def obtener_presentacion(presentacion_id):
    """
    Obtiene una presentación por ID.
    """
    try:
        presentacion = obtener_use_case.ejecutar(presentacion_id)
        
        if not presentacion:
            return jsonify({'error': 'Presentación no encontrada'}), 404
        
        return jsonify({
            'id': presentacion.id,
            'nombre': presentacion.nombre,
            'unidades': presentacion.unidades
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@presentacion_bp.route('/', methods=['GET'])
def listar_presentaciones():
    """
    Lista todas las presentaciones.
    """
    try:
        presentaciones = listar_use_case.ejecutar()
        
        return jsonify([
            {
                'id': p.id,
                'nombre': p.nombre,
                'unidades': p.unidades
            }
            for p in presentaciones
        ]), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@presentacion_bp.route('/<int:presentacion_id>', methods=['PUT'])
def actualizar_presentacion(presentacion_id):
    """
    Actualiza una presentación existente.
    
    Body JSON:
    {
        "nombre": "string",
        "unidades": int
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'nombre' not in data or 'unidades' not in data:
            return jsonify({'error': 'Faltan campos requeridos'}), 400
        
        presentacion = actualizar_use_case.ejecutar(
            id=presentacion_id,
            nombre=data['nombre'],
            unidades=data['unidades']
        )
        
        return jsonify({
            'id': presentacion.id,
            'nombre': presentacion.nombre,
            'unidades': presentacion.unidades
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@presentacion_bp.route('/<int:presentacion_id>', methods=['DELETE'])
def eliminar_presentacion(presentacion_id):
    """
    Elimina una presentación por ID.
    """
    try:
        eliminado = eliminar_use_case.ejecutar(presentacion_id)
        
        if not eliminado:
            return jsonify({'error': 'Presentación no encontrada'}), 404
        
        return jsonify({'message': 'Presentación eliminada correctamente'}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
