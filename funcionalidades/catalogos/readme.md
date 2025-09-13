# Tutorial Flask - Funcionalidades

## Primer Paso: Estructura de Directorios

El primer paso en el desarrollo de nuestra aplicación Flask es crear la estructura de directorios que contendrá todas las funcionalidades del sistema.

### Estructura Inicial

```
funcionalidades/
├── catalogos/          # Módulo de catálogos (primer módulo a implementar)
└── [otros_módulos]/    # Futuras funcionalidades
```

### Catálogos

Este directorio (`catalogos/`) será el primer módulo que implementaremos, conteniendo toda la lógica relacionada con la gestión de catálogos en nuestra aplicación Flask.

## Arquitectura Limpia (Clean Architecture)

Para este proyecto utilizaremos **Clean Architecture** como patrón de diseño, lo que nos permitirá:

- **Separación de responsabilidades**: Cada capa tiene una responsabilidad específica
- **Independencia de frameworks**: La lógica de negocio no depende de Flask
- **Testabilidad**: Fácil creación de tests unitarios
- **Mantenibilidad**: Código más fácil de mantener y extender
- **Flexibilidad**: Fácil cambio de tecnologías sin afectar la lógica de negocio

### Estructura del Módulo Catálogos

```
catalogos/
├── entities/           # Entidades del dominio (reglas de negocio)
├── use_cases/         # Casos de uso (lógica de aplicación)
├── repositories/      # Interfaces para acceso a datos
├── infrastructure/    # Implementaciones concretas (base de datos, APIs)
├── controllers/       # Controladores web (Flask routes)
└── views/            # Templates y vistas
```

### Entities

La carpeta `entities/` contiene todas las entidades del dominio para la funcionalidad de catálogos. Las entidades representan los objetos de negocio principales y contienen la lógica de dominio.

#### Arquitectura de las Entidades

**Uso del decorador `@dataclass`:**
- **Automatización**: Genera automáticamente métodos como `__init__`, `__repr__`, `__eq__`
- **Menos código boilerplate**: Reduce la cantidad de código repetitivo
- **Inmutabilidad opcional**: Permite hacer las entidades inmutables con `frozen=True`
- **Validación integrada**: Facilita la implementación de validaciones en `__post_init__`

**Tipado en Python:**
- **Claridad de código**: Hace explícito qué tipos de datos espera cada campo
- **Detección temprana de errores**: Herramientas como mypy pueden detectar errores de tipo
- **Documentación viva**: Los tipos sirven como documentación del código
- **Mejor IDE support**: Autocompletado y detección de errores en tiempo real
- **Mantenibilidad**: Facilita el mantenimiento y refactoring del código

#### Entidades Implementadas

**PresentacionEntity** (`presentacion_entity.py`):
- **Campos**:
  - `id` (Optional[int]): Identificador único de la presentación (opcional)
  - `nombre` (str): Nombre descriptivo de la presentación
  - `unidades` (int): Cantidad de unidades que contiene
- **Características**:
  - Utiliza el decorador `@dataclass` para generar automáticamente métodos como `__init__`, `__repr__`, `__eq__`
  - Tipado explícito con `Optional[int]`, `str` e `int` para mayor claridad y detección temprana de errores
  - Entidad simple del dominio sin lógica de negocio compleja

### Repositories

La carpeta `repositories/` contiene las interfaces abstractas para el acceso a datos. Los repositories definen los contratos que deben cumplir las implementaciones concretas de persistencia.

#### Repositories Implementados

**PresentacionRepository** (`presentacion_repository.py`):
- **Métodos CRUD**:
  - `agregar(presentacion)`: Agrega una nueva presentación
  - `modificar(presentacion)`: Modifica una presentación existente
  - `eliminar(id)`: Elimina una presentación por ID
  - `listar()`: Obtiene todas las presentaciones
  - `get_by_id(id)`: Obtiene una presentación por ID
- **Características**:
  - Interfaz abstracta (ABC) que define el contrato
  - Independiente de la tecnología de persistencia
  - Tipado explícito para todos los métodos
  - Documentación completa de parámetros y retornos

### Use Cases

La carpeta `use_cases/` contiene la lógica de aplicación que orquesta las operaciones de negocio. Los casos de uso encapsulan las reglas de negocio y coordinan entre entidades y repositories.

#### Use Cases Implementados

**CrearPresentacionUseCase** (`crear_presentacion_use_case.py`):
- **Funcionalidad**: Crea una nueva presentación
- **Retorna**: PresentacionEntity con ID asignado

**ObtenerPresentacionUseCase** (`obtener_presentacion_use_case.py`):
- **Funcionalidad**: Obtiene una presentación por ID
- **Retorna**: PresentacionEntity o None

**ListarPresentacionesUseCase** (`listar_presentaciones_use_case.py`):
- **Funcionalidad**: Obtiene todas las presentaciones
- **Retorna**: Lista de PresentacionEntity

**ActualizarPresentacionUseCase** (`actualizar_presentacion_use_case.py`):
- **Funcionalidad**: Actualiza una presentación existente
- **Retorna**: PresentacionEntity actualizada

**EliminarPresentacionUseCase** (`eliminar_presentacion_use_case.py`):
- **Funcionalidad**: Elimina una presentación
- **Retorna**: Boolean indicando éxito

**Características de los Use Cases:**
- Utilizan constructor `__init__` explícito para mayor claridad educativa
- Encapsulan la lógica de negocio específica
- Coordinan entre entidades y repositories
- Son independientes de la interfaz de usuario
- Implementación simple sin validaciones complejas
- Tipado explícito para todos los parámetros y métodos

### Infrastructure

La carpeta `infrastructure/` contendrá las implementaciones concretas de los repositories y la configuración de la base de datos usando SQLAlchemy y Flask.

#### Archivos de Infrastructure

**PresentacionModel** (`presentacion_model.py`):
- **Funcionalidad**: Modelo Flask-SQLAlchemy para la tabla de presentaciones
- **Características**:
  - Mapea la entidad PresentacionEntity a una tabla de base de datos
  - Usa Flask-SQLAlchemy con db.Model
  - Define la estructura de la tabla con db.Column, db.Integer, db.String
  - Incluye clave primaria autoincremental
  - Tabla: `presentaciones` con campos id, nombre, unidades

**PresentacionRepositoryImpl** (`presentacion_repository_impl.py`):
- **Funcionalidad**: Implementación concreta del repository usando Flask-SQLAlchemy
- **Métodos implementados**:
  - `agregar()`: Inserta nueva presentación en la base de datos
  - `modificar()`: Actualiza presentación existente
  - `eliminar()`: Elimina presentación por ID
  - `listar()`: Obtiene todas las presentaciones
  - `get_by_id()`: Obtiene presentación por ID
- **Características**:
  - Implementa la interfaz PresentacionRepository
  - Usa Flask-SQLAlchemy con db.session para operaciones
  - Convierte entre modelos Flask-SQLAlchemy y entidades del dominio
  - Maneja transacciones con db.session.commit()

**Database** (`database.py`):
- **Funcionalidad**: Configuración de base de datos con Flask-Migrate
- **Características**:
  - Integración con Flask-SQLAlchemy
  - Configuración de Flask-Migrate para migraciones
  - Función `init_database(app)` para inicializar con Flask
  - Configuración automática de SQLALCHEMY_DATABASE_URI

**Config** (`config.py`):
- **Funcionalidad**: String de conexión por ambiente
- **Entornos**:
  - **Desarrollo**: SQLite local (`catalogos.db`)
  - **Producción**: PostgreSQL
- **Variable de entorno**: `ENVIRONMENT=production` para cambiar a PostgreSQL

**Comandos de Flask-Migrate:**
```bash
# Inicializar migraciones
flask db init

# Crear migración
flask db migrate -m "Crear tabla presentaciones"

# Aplicar migración
flask db upgrade
```

### Controllers

La carpeta `controllers/` contiene los controladores web que manejan las rutas HTTP y coordinan con los use cases.

#### Controllers Implementados

**PresentacionController** (`presentacion_controller.py`):
- **Funcionalidad**: Controlador REST para operaciones CRUD de presentaciones
- **Blueprint**: `presentacion_bp` con prefijo `/api/presentaciones`
- **Rutas implementadas**:
  - `POST /api/presentaciones/`: Crear presentación
  - `GET /api/presentaciones/<id>`: Obtener presentación por ID
  - `GET /api/presentaciones/`: Listar todas las presentaciones
  - `PUT /api/presentaciones/<id>`: Actualizar presentación
  - `DELETE /api/presentaciones/<id>`: Eliminar presentación
- **Características**:
  - Usa Flask Blueprint para organización modular
  - Coordina con use cases para lógica de negocio
  - Retorna respuestas JSON
  - Manejo de errores HTTP (400, 404, 500)
  - Validación de datos de entrada

## Aplicación Flask Principal

### Archivos de la aplicación:

**app.py** (raíz del proyecto):
- **Funcionalidad**: Aplicación Flask principal
- **Características**:
  - Factory function `create_app()` para crear la aplicación
  - Configuración de Flask (SECRET_KEY, debug)
  - Inicialización de base de datos con `init_database()`
  - Registro del Blueprint `presentacion_bp`
  - Servidor de desarrollo en puerto 5000

**requirements.txt**:
- **Dependencias**:
  - Flask==2.3.3
  - Flask-SQLAlchemy==3.0.5
  - Flask-Migrate==4.0.5
  - psycopg2-binary==2.9.7

### Comandos para ejecutar:

```bash
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Inicializar migraciones
flask db init

# 3. Crear migración
flask db migrate -m "Crear tabla presentaciones"

# 4. Aplicar migración
flask db upgrade

# 5. Ejecutar aplicación
python app.py
```

### Dependencias instaladas:
- ✅ Flask==2.3.3
- ✅ Flask-SQLAlchemy==3.0.5
- ✅ Flask-Migrate==4.0.5
- ✅ psycopg2-binary==2.9.7

### Endpoints disponibles:
- `POST /api/presentaciones/` - Crear presentación
- `GET /api/presentaciones/` - Listar presentaciones
- `GET /api/presentaciones/<id>` - Obtener presentación
- `PUT /api/presentaciones/<id>` - Actualizar presentación
- `DELETE /api/presentaciones/<id>` - Eliminar presentación

**Proyecto completado** ✅
