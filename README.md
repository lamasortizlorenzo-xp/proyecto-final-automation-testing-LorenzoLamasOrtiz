# Proyecto Final — Un Framework de Automatización de Pruebas (QA Automation)

Framework de pruebas automatizadas desarrollado en Python como trabajo final del curso de Automatización QA (Talento Tech).

## Propósito del proyecto
Este proyecto tiene como objetivo automatizar pruebas funcionales sobre la interfaz web (UI) y la API, aplicando buenas prácticas como Page Object Model (POM) y separación de datos de prueba en archivos externos. Para facilitar el análisis de resultados, cuenta con registro de logs, capturas de pantalla ante errores y reportes finales en formato HTML.

## Tecnologías utilizadas
- **Python**
- **Pytest** (runner y parametrización)
- **Selenium WebDriver** (automatización UI en `saucedemo.com`)
- **Requests** (automatización API en `JSONPlaceholder`)
- **pytest-html** (reporte visual en HTML)
- **Git & GitHub** (control de versiones y repositorio público)

## Estructura del proyecto
- `data/`: archivos de datos externos (`login_data.json`).
- `logs/`: registros de ejecución generados automáticamente.
- `pages/`: clases bajo el patrón Page Object Model (`base_page.py`, `login_page.py`, `inventory_page.py`).
- `reports/`: reportes HTML generados tras cada corrida (`report.html`).
- `screenshots/`: capturas de pantalla tomadas automáticamente cuando falla una prueba.
- `tests/`: pruebas automatizadas de UI (`test_ui_saucedemo.py`) y API (`test_api_jsonplaceholder.py`).
- `utils/`: utilidades transversales como el logger (`logger.py`).
- `conftest.py`: fixtures de WebDriver y hook para captura en fallos y adjunto al reporte.
- `pytest.ini`: configuración por defecto de Pytest y generación de reportes.

## Instalación de dependencias
1. Crear y activar el entorno virtual (`.venv`).
2. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## Ejecución de pruebas
Con el entorno virtual activado y ubicados en la raíz del proyecto:
```bash
pytest
```

## Cómo interpretar los reportes
- En la consola de `pytest` se muestra el estado de cada prueba (`PASSED` / `FAILED`) y el tiempo total de ejecución.
- Al finalizar se genera `reports/report.html`, donde se visualiza el resumen de casos aprobados y fallidos, duración, trazas de error y capturas asociadas a pruebas fallidas.
- Los archivos en `logs/` registran el paso a paso de cada ejecución para facilitar la depuración.

## Buenas prácticas aplicadas
- Pruebas independientes con fixtures y Page Object Model.
- Capturas automáticas y registro de logs ante fallos.