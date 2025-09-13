# Makefile para el proyecto Tutorial Flask

.PHONY: help install test test-coverage test-html clean lint format

# Variables
PYTHON = python
PIP = pip
PYTEST = pytest

help: ## Mostrar ayuda
	@echo "Comandos disponibles:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Instalar dependencias
	$(PIP) install -r requirements.txt

test: ## Ejecutar tests
	$(PYTHON) -m $(PYTEST) tests/ -v

test-coverage: ## Ejecutar tests con coverage
	$(PYTHON) -m $(PYTEST) tests/ -v --cov=funcionalidades --cov-report=term-missing

test-html: ## Ejecutar tests y generar reporte HTML
	$(PYTHON) -m $(PYTEST) tests/ --cov=funcionalidades --cov-report=html --cov-report=term-missing
	@echo "Reporte HTML generado en: htmlcov/index.html"

test-full: ## Ejecutar tests con todos los reportes
	$(PYTHON) run_tests_with_coverage.py

clean: ## Limpiar archivos generados
	rm -f .coverage
	rm -f coverage.xml
	rm -rf htmlcov
	rm -rf __pycache__
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

lint: ## Ejecutar linter (si tienes flake8 o similar instalado)
	@echo "Ejecutando linter..."
	@if command -v flake8 >/dev/null 2>&1; then \
		flake8 funcionalidades/ tests/; \
	else \
		echo "flake8 no está instalado. Instálalo con: pip install flake8"; \
	fi

format: ## Formatear código (si tienes black instalado)
	@echo "Formateando código..."
	@if command -v black >/dev/null 2>&1; then \
		black funcionalidades/ tests/; \
	else \
		echo "black no está instalado. Instálalo con: pip install black"; \
	fi

dev-install: ## Instalar dependencias de desarrollo
	$(PIP) install -r requirements.txt
	$(PIP) install flake8 black

run: ## Ejecutar la aplicación Flask
	$(PYTHON) app.py

# Comandos específicos para tests
test-entities: ## Ejecutar solo tests de entidades
	$(PYTHON) -m $(PYTEST) tests/entities/ -v

test-use-cases: ## Ejecutar solo tests de use cases
	$(PYTHON) -m $(PYTEST) tests/use_cases/ -v

test-watch: ## Ejecutar tests en modo watch (requiere pytest-watch)
	@if command -v ptw >/dev/null 2>&1; then \
		ptw tests/; \
	else \
		echo "pytest-watch no está instalado. Instálalo con: pip install pytest-watch"; \
	fi
