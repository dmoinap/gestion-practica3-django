# Changelog

Todos los cambios relevantes de este proyecto se documentan en este archivo.

El formato se basa en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/)
y el proyecto sigue [Versionado Semántico](https://semver.org/lang/es/).

## [Unreleased]

### Added

- Pruebas de la API de mensajes (`mensajes/tests.py`) que respetan la variabilidad:
  en la edición BASICA `GET /api/mensajes/` devuelve 404; en la edición PREMIUM
  devuelve 200 y un `POST` válido devuelve 201.
- Carpeta `docs/` con la documentación del modelo de características
  (comunes y Premium) y de cómo ejecutar cada variante.
- Este `CHANGELOG.md`.
