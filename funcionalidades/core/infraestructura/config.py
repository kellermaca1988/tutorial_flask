"""
Configuración de base de datos por ambiente.
"""

import os

# Obtener ambiente desde variable de entorno
ENVIRONMENT = os.getenv('ENVIRONMENT', 'development')

# String de conexión según el ambiente
if ENVIRONMENT == 'production':
    # PostgreSQL para producción
    DATABASE_URL = "postgresql://user:password@localhost:5432/catalogos"
else:
    # SQLite para desarrollo
    DATABASE_URL = "sqlite:///catalogos.db"
