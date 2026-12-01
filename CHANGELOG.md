# Changelog

Todos los cambios relevantes de este proyecto se documentan en este archivo.

El formato se basa en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/)
y el proyecto sigue [Versionado Semántico](https://semver.org/lang/es/).

## [Unreleased]

## [1.1.0] - 2026-11-30

### Added

- Variantes **Básica** y **Premium** seleccionables con la variable de entorno
  `EDICION`; GraphQL y la API de mensajes solo se habilitan en Premium.
- Despliegue de la aplicación en Render.
- Job `deploy` en el pipeline de CI que llama al deploy hook de Render solo en
  push a `main` y únicamente si el job de pruebas pasa (`needs: test`).
- Pruebas de la API de mensajes (`mensajes/tests.py`) que respetan la variabilidad:
  en la edición BASICA `GET /api/mensajes/` devuelve 404; en la edición PREMIUM
  devuelve 200 y un `POST` válido devuelve 201.
- Carpeta `docs/` con la documentación del modelo de características
  (comunes y Premium) y de cómo ejecutar cada variante.
- Este `CHANGELOG.md`.
