# Documentación: variabilidad del sistema

Este proyecto es una pequeña **línea de productos de software**: a partir del mismo
código se generan dos variantes, **Básica** y **Premium**. La variante se elige
con la variable de entorno `EDICION` al arrancar la aplicación.

## Modelo de características

```text
Sistema de gestión (Django)
├── Características comunes (obligatorias, en ambas ediciones)
│   ├── Empresas          → app `empresa`
│   ├── Productos         → app `productos`
│   ├── Categorías        → app `productos` (modelo `Categoria`)
│   └── Administración    → panel de Django en /admin/
└── Características Premium (opcionales, solo EDICION=PREMIUM)
    ├── API GraphQL       → /graphql/
    └── API de mensajes   → /api/mensajes/ (REST, app `mensajes`)
```

| Característica    | Ruta              | BASICA | PREMIUM |
|-------------------|-------------------|:------:|:-------:|
| Página de inicio  | `/`               |   ✅   |   ✅    |
| Empresas          | `/admin/`         |   ✅   |   ✅    |
| Productos         | `/admin/`         |   ✅   |   ✅    |
| Categorías        | `/admin/`         |   ✅   |   ✅    |
| Administración    | `/admin/`         |   ✅   |   ✅    |
| API GraphQL       | `/graphql/`       |   ❌   |   ✅    |
| API de mensajes   | `/api/mensajes/`  |   ❌   |   ✅    |

### Cómo se implementa

En `app/settings.py` se lee la edición y se derivan los *flags* de cada
característica opcional:

```python
EDICION = os.getenv("EDICION", "BASICA").strip().upper()  # BASICA por defecto
HABILITAR_GRAPHQL  = EDICION == "PREMIUM"
HABILITAR_MENSAJES = EDICION == "PREMIUM"
```

Cualquier otro valor de `EDICION` lanza `ImproperlyConfigured` y la aplicación no arranca.

En `app/urls.py` las rutas opcionales solo se registran si su flag está activo,
así que en la edición Básica `/graphql/` y `/api/mensajes/` responden **404**.

## Cómo ejecutar cada variante

Requisitos previos: dependencias instaladas (`pip install -r requirements.txt`),
una base de datos PostgreSQL y un archivo `.env` (o variables de entorno) con
`DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT` y `SECRET_KEY`.

```bash
python manage.py migrate
```

### Edición Básica

Linux / macOS / Git Bash:

```bash
EDICION=BASICA python manage.py runserver
```

PowerShell:

```powershell
$env:EDICION = "BASICA"; python manage.py runserver
```

### Edición Premium

Linux / macOS / Git Bash:

```bash
EDICION=PREMIUM python manage.py runserver
```

PowerShell:

```powershell
$env:EDICION = "PREMIUM"; python manage.py runserver
```

### Docker Compose

Agrega `EDICION=BASICA` o `EDICION=PREMIUM` al archivo `.env` que usa el servicio
`web` y levanta los contenedores:

```bash
docker compose up
```

## Pruebas por variante

Las pruebas se adaptan a la edición activa:

- `app/test_variabilidad.py`: verifica los flags y qué rutas existen en cada edición.
- `mensajes/tests.py`: usa `skipUnless` para que cada prueba corra solo en su variante.
  - **BASICA**: `GET /api/mensajes/` → 404.
  - **PREMIUM**: `GET /api/mensajes/` → 200 y `POST` con datos válidos → 201.

Para ejecutar ambas variantes localmente:

```bash
EDICION=BASICA python manage.py test -v 2
EDICION=PREMIUM python manage.py test -v 2
```

El pipeline de CI (`.github/workflows/ci.yml`) ejecuta exactamente estos dos
comandos contra un servicio PostgreSQL, de modo que ambas variantes se validan
en cada push y pull request.
