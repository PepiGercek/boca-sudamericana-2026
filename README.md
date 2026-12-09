# Boca Juniors en la Copa Sudamericana 2026

Este proyecto reúne los datos y el código de análisis de los nueve partidos de Boca Juniors en la Copa Sudamericana 2026. El análisis servirá de base para un carrusel de LinkedIn.

## Datos y fuentes

- [CSV de los nueve partidos](data/processed/boca_sudamericana_2026.csv)
- [Documentación de fuentes](docs/fuentes.md)
- [Código de análisis](src/conmebol_analytics/)
- [Pruebas](tests/)

El carrusel también analiza goles esperados (xG), remates totales y posesión. Las fichas de los nueve partidos y el método de cálculo están en la [documentación de fuentes](docs/fuentes.md#métricas-del-carrusel).

## Pruebas locales

Se requiere Python 3.11 o posterior. Desde la raíz del proyecto:

1. Instalá el proyecto y sus dependencias de prueba con `python -m pip install -e ".[test]"`.
2. Ejecutá las pruebas con `python -m pytest`.

Con el CSV incluido, se espera que pasen 7 pruebas y se omitan 2 que requieren los HTML de CONMEBOL. Para correr las 9, guardá el artículo y las cinco fichas en `data/raw/sudamericana_2026/` con los nombres que figuran en la documentación de fuentes.
