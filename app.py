"""
Aplicación Flask principal.

Esta es la aplicación principal que configura Flask, registra los Blueprints
y inicializa la base de datos.
"""

from flask import Flask
from funcionalidades.core.infraestructura.database import init_database
from funcionalidades.catalogos.presentation.controllers.presentacion_controller import presentacion_bp

def create_app():
    """
    Factory function para crear la aplicación Flask.
    
    Returns:
        Flask: Instancia de la aplicación Flask configurada
    """
    app = Flask(__name__)
    
    # Configuración básica
    app.config['SECRET_KEY'] = 'dev-secret-key'
    
    # Inicializar base de datos
    init_database(app)
    
    # Registrar Blueprints
    app.register_blueprint(presentacion_bp)
    
    return app

# Crear la aplicación
app = create_app()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8000)
