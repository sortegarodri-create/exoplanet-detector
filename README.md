# 🌌 Exoplanet Detector

Proyecto de Machine Learning para la detección de exoplanetas utilizando datos reales de la misión Kepler de la NASA.
INFORMACIÓN MÁS COMPLETA EN EL DOCUMENTO DE APUNTES Y ANOTACIONES (escrito a mano, en español)

## Objetivos

- Aprender el flujo completo de un proyecto de Data Science.
- Trabajar con datos científicos reales.
- Comparar diferentes modelos de Machine Learning.
- Desplegar una aplicación con Streamlit.

## Tecnologías

- Python
- Git
- Jupyter Notebook
- Lightkurve
- Pandas
- Matplotlib

## Estructura

```
data/
notebooks/
src/
models/
tests/
docs/
app/
```

## Fuente de datos

Curvas de luz obtenidas por la misión **Kepler** de la NASA mediante la librería **Lightkurve**.

## Primer contacto con los datos

En esta fase se han descargado y explorado las primeras curvas de luz reales de la misión Kepler utilizando la librería Lightkurve. El objetivo ha sido comprender la estructura de los datos antes de comenzar cualquier proceso de limpieza o modelado.

## Exploración del objeto LightCurve

Se analizó la estructura interna del objeto `LightCurve` para comprender qué información almacena y qué operaciones permite realizar antes de comenzar el preprocesamiento de las curvas de luz.

## Preprocesamiento inicial

Se inició la limpieza de las curvas de luz utilizando las herramientas proporcionadas por `LightCurve`. No se encontraron valores NaN (usando np.isnan), por lo que no hizo falta eliminar ningún valor en este punto.

## Normalización de curvas de luz

Se normalizaron las curvas de luz para trabajar con una escala común, permitiendo comparar observaciones de diferentes estrellas sin que el brillo absoluto influyera en el análisis.

## Organización del dataset

Se comenzó la preparación de un conjunto de curvas de luz reales, organizándolas de forma estructurada para facilitar las siguientes fases del proyecto, como el preprocesamiento y el entrenamiento de modelos.git 

## Refactorización del preprocesamiento

Durante esta fase, el código desarrollado inicialmente en los notebooks se reorganizó en módulos reutilizables dentro de `src/preprocessing`. Se implementaron funciones para buscar, descargar, limpiar y normalizar curvas de luz, separando la lógica del proyecto de la experimentación y mejorando la organización, reutilización y mantenibilidad del código.

### Funciones implementadas

- `search()`: busca curvas de luz mediante el nombre del objetivo.
- `download_lc()`: descarga las curvas encontradas.
- `delete_nan_values()`: elimina observaciones con valores inválidos.
- `normalize_data()`: normaliza las curvas de luz.
- `show_curve()`: representa gráficamente las curvas.

## Arquitectura del proyecto

Se reorganizó el código siguiendo el principio de separación de responsabilidades. La adquisición de datos, el preprocesamiento y la visualización se distribuyeron en módulos independientes dentro de `src`, mejorando la modularidad, la reutilización y el mantenimiento del proyecto.