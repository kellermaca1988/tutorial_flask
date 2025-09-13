"""
Configuración de base de datos para el módulo de catálogos.

Este archivo contiene la configuración de SQLAlchemy para la conexión
a la base de datos con Flask-Migrate.
"""

from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from .config import DATABASE_URL

# Inicializar SQLAlchemy
db = SQLAlchemy()

# Inicializar Flask-Migrate
migrate = Migrate()


def init_database(app):
    """
    Inicializa la base de datos con la aplicación Flask.
    
    Args:
        app: Instancia de la aplicación Flask
    """
    # Configurar la URL de la base de datos
    app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_URL
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Inicializar extensiones
    db.init_app(app)
    migrate.init_app(app, db)
