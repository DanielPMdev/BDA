# Taller Cátedra de Datos Valencia — Análisis Geoespacial

> Asignatura: Big Data Aplicado  
> Curso de Especialización en Inteligencia Artificial y Big Data

## 📌 Descripción

Este bloque temático corresponde al taller organizado con la Cátedra de Datos Abiertos del Ayuntamiento de Valencia (Datathon IES Abastos). El taller aborda el análisis y la visualización de datos geoespaciales urbanos, centrándose en el sistema de bicicletas públicas ValenBici. Se trabaja con datos abiertos en tiempo real descargados de la plataforma OpenDataSoft del Ayuntamiento de Valencia, combinando técnicas de consumo de APIs, procesamiento geoespacial y generación de mapas interactivos.

## 🎯 Objetivos de Aprendizaje

- Comprender cómo consumir APIs de datos abiertos para obtener datasets geoespaciales en tiempo real.
- Implementar un pipeline de descarga, transformación y visualización de datos geográficos con Python.
- Generar mapas temáticos con capas de información superpuestas (disponibilidad de bicicletas por estación).
- Utilizar QGIS para analizar datos geoespaciales almacenados en formato GeoPackage.
- Evaluar patrones de movilidad urbana a partir de datos de disponibilidad de bicicletas por distrito.

## 🧠 Contenidos

### Datos Abiertos y APIs Geoespaciales

El taller parte de la descarga de datos en tiempo real desde la API de Valencia Open Data (`valencia.opendatasoft.com`), concretamente del dataset de disponibilidad de ValenBici. Los datos se obtienen en formato GeoJSON y contienen la posición geográfica de cada estación junto con el número de bicicletas disponibles y huecos libres.

### Generación de Mapas con Python

El script principal (`valenbisi_huecos_2026.py`) implementa un flujo completo:

1. **Descarga del dataset** en tiempo real desde la API mediante `requests`.
2. **Procesamiento geoespacial** con `geopandas`, reproyectando las coordenadas al sistema EPSG:3857 para compatibilidad con mapas base.
3. **Visualización cartográfica** con `matplotlib` y `contextily`, añadiendo imágenes satélite de Esri como capa base.
4. **Codificación por colores** según el porcentaje de disponibilidad de bicicletas (verde >70%, amarillo 30%-70%, rojo <30%).
5. **Elementos cartográficos** profesionales: leyenda, flecha norte, barra de escala y marca temporal.
6. **Actualización automática** cada 10 minutos mediante una interfaz GUI con `tkinter` que muestra los mapas como animación.

### Análisis por Distritos con QGIS

El archivo `BicisxDistrito.gpkg` es un GeoPackage que contiene datos agregados de bicicletas por distrito de Valencia, pensado para análisis espacial en QGIS. El proyecto `Mapa Disponibilidad ValenBici.qgz` permite visualizar y explorar estos datos directamente en el entorno de escritorio de QGIS.

## 🛠️ Tecnologías y Librerías

| Herramienta | Uso en este tema |
|---|---|
| Python | Lenguaje principal para descarga y procesamiento de datos |
| requests | Consumo de la API de datos abiertos de Valencia |
| geopandas | Procesamiento de datos geoespaciales (GeoDataFrames) |
| contextily | Añadir mapas base satélite (Esri WorldImagery) |
| matplotlib | Generación de gráficos y mapas temáticos |
| matplotlib-scalebar | Barra de escala en los mapas |
| Pillow | Manipulación de imágenes para la GUI |
| tkinter | Interfaz gráfica con actualización automática |
| QGIS | Análisis y visualización de datos geoespaciales en escritorio |

## 📁 Archivos

| Archivo | Tipo | Descripción |
|---|---|---|
| `BicisxDistrito.gpkg` | Datos geoespaciales | GeoPackage con datos agregados de bicicletas por distrito de Valencia |
| `Mapa Disponibilidad ValenBici.qgz` | Proyecto QGIS | Proyecto de QGIS para visualizar la disponibilidad de ValenBici en mapa |
| `taller_catedra_dades_valencia/` | Directorio | Materiales del taller: presentación, scripts y datasets |
| `taller_catedra_dades_valencia/Datathon IES Abastos. 06-03-2026.pptx` | Presentación | Diapositivas del Datathon IES Abastos |
| `taller_catedra_dades_valencia/Taller_IES_Abastos_SIG/Habitantes_Distritos.xlsx` | Dataset | Datos de habitantes por distrito de Valencia |
| `taller_catedra_dades_valencia/Ejercicio_taller/valenbisi_huecos_2026.py` | Script Python | Script principal: descarga datos de ValenBici, genera mapas con matplotlib y muestra una GUI con actualización automática |
| `taller_catedra_dades_valencia/Ejercicio_taller/librerias.txt` | Dependencias | Lista de librerías Python necesarias para ejecutar el script |
| `taller_catedra_dades_valencia/Ejercicio_taller/geojson/` | Directorio | Carpeta de salida para los archivos GeoJSON descargados de la API |
| `taller_catedra_dades_valencia/Ejercicio_taller/mapas/` | Directorio | Carpeta de salida para los mapas PNG generados |

## 🚀 Cómo ejecutar

```bash
cd taller_catedra_dades_valencia/Ejercicio_taller

# Instalar dependencias
pip install Pillow requests geopandas contextily matplotlib matplotlib-scalebar

# Ejecutar el script de visualización en tiempo real
python valenbisi_huecos_2026.py
```

> **Nota:** El script abre una ventana GUI con `tkinter` que descarga datos de la API de Valencia cada 10 minutos y muestra los mapas generados como animación. Requiere conexión a internet.

## 🔗 Relación con otros temas

Este taller es una aplicación práctica transversal que demuestra el ciclo completo del dato —desde la ingesta mediante API hasta la visualización geoespacial— y se relaciona con los conceptos de ingesta de datos vistos en la UD1 (Web Scraping) y con el análisis de datos de la UD3 (Elasticsearch + Kibana).
