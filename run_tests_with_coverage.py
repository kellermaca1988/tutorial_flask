#!/usr/bin/env python3
"""
Script para ejecutar tests con coverage.

Este script ejecuta todos los tests del proyecto y genera reportes de cobertura
en diferentes formatos (terminal, HTML, XML).
"""

import subprocess
import sys
import os


def run_command(command, description):
    """Ejecuta un comando y maneja errores."""
    print(f"\n{'='*60}")
    print(f"Ejecutando: {description}")
    print(f"Comando: {command}")
    print(f"{'='*60}")
    
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print("STDERR:", result.stderr)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error ejecutando comando: {e}")
        print(f"STDOUT: {e.stdout}")
        print(f"STDERR: {e.stderr}")
        return False


def main():
    """Función principal del script."""
    print("🧪 Ejecutando Tests con Coverage")
    print("=" * 60)
    
    # Verificar que estamos en el directorio correcto
    if not os.path.exists("funcionalidades"):
        print("❌ Error: No se encontró el directorio 'funcionalidades'")
        print("   Asegúrate de ejecutar este script desde la raíz del proyecto")
        sys.exit(1)
    
    # Limpiar archivos de coverage anteriores
    print("🧹 Limpiando archivos de coverage anteriores...")
    cleanup_commands = [
        "rm -f .coverage",
        "rm -f coverage.xml", 
        "rm -rf htmlcov"
    ]
    
    for cmd in cleanup_commands:
        subprocess.run(cmd, shell=True, capture_output=True)
    
    # Ejecutar tests con coverage
    commands = [
        {
            "command": "python -m pytest tests/ -v --cov=funcionalidades --cov-report=term-missing",
            "description": "Tests con reporte de coverage en terminal"
        },
        {
            "command": "python -m pytest tests/ --cov=funcionalidades --cov-report=html",
            "description": "Generando reporte HTML de coverage"
        },
        {
            "command": "python -m pytest tests/ --cov=funcionalidades --cov-report=xml",
            "description": "Generando reporte XML de coverage"
        }
    ]
    
    success = True
    for cmd_info in commands:
        if not run_command(cmd_info["command"], cmd_info["description"]):
            success = False
            break
    
    if success:
        print(f"\n{'='*60}")
        print("✅ Tests ejecutados exitosamente!")
        print("📊 Reportes de coverage generados:")
        print("   - Terminal: Ya mostrado arriba")
        print("   - HTML: htmlcov/index.html")
        print("   - XML: coverage.xml")
        print(f"{'='*60}")
        
        # Mostrar resumen de archivos generados
        if os.path.exists("htmlcov/index.html"):
            print(f"🌐 Para ver el reporte HTML, abre: file://{os.path.abspath('htmlcov/index.html')}")
    else:
        print(f"\n{'='*60}")
        print("❌ Algunos tests fallaron o hubo errores en la ejecución")
        print(f"{'='*60}")
        sys.exit(1)


if __name__ == "__main__":
    main()
