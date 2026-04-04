# Web Scraping — Extracción Automatizada de Datos Web

> Asignatura: Big Data Aplicado  
> Curso de Especialización en Inteligencia Artificial y Big Data

## 📌 Descripción

Esta unidad didáctica introduce las técnicas de **web scraping** para la extracción automatizada de datos desde páginas web. Se aborda la primera fase del ciclo de vida del dato en un proyecto de Big Data: la **ingesta**, aprendiendo a recopilar información estructurada a partir de fuentes no estructuradas (HTML). Los ejercicios cubren desde casos básicos de scraping sobre tiendas online hasta proyectos completos de extracción de catálogos de productos.

## 🎯 Objetivos de Aprendizaje

- Comprender los fundamentos del web scraping y su papel en la ingesta de datos.
- Implementar scripts de extracción de datos web utilizando `requests` y `BeautifulSoup`.
- Analizar la estructura HTML de una página web para identificar selectores CSS y etiquetas relevantes.
- Extraer información estructurada (nombres, precios, URLs) de páginas de comercio electrónico.
- Evaluar las consideraciones éticas y legales del scraping de datos.

## 🧠 Contenidos

### Fundamentos del Web Scraping

El scraping web consiste en automatizar la descarga y el análisis de páginas HTML para extraer datos específicos. Se basa en el uso de peticiones HTTP (`GET`) para obtener el contenido de la página y un parser HTML para navegar por el árbol DOM y localizar los elementos deseados.

### Flujo de Trabajo Típico

1. **Petición HTTP**: Se envía una solicitud `GET` al servidor con cabeceras (`User-Agent`) que simulan un navegador convencional para evitar bloqueos.
2. **Parsing del HTML**: El contenido de la respuesta se analiza con un parser (`lxml` en este caso) que convierte el HTML en un árbol navegable.
3. **Selección de elementos**: Se utilizan métodos como `find()` y `find_all()` para localizar contenedores (`<ul>`, `<li>`) y extraer datos de etiquetas concretas (`<p>`, `<bdi>`, `<a>`).
4. **Extracción y presentación**: Los datos extraídos (nombre del producto, precio, URL) se formatean y se presentan de forma estructurada.

### Ejemplo Práctico: Farmacia Carrascosa

El notebook `EjemploScraping_FarmaciaCarrascosa.ipynb` demuestra el scraping de una farmacia online, extrayendo de cada producto:
- **Nombre** del producto (desde `<p class="woocommerce-loop-product__title">`)
- **Precio** (desde la etiqueta `<bdi>`)
- **URL** del producto (desde el atributo `href` del enlace `<a>`)

## 🛠️ Tecnologías y Librerías

| Herramienta | Uso en este tema |
|---|---|
| Python | Lenguaje principal de scripting |
| requests | Realización de peticiones HTTP a las páginas web |
| BeautifulSoup (bs4) | Parsing y navegación del árbol HTML |
| lxml | Parser HTML de alto rendimiento |
| Jupyter Notebook | Entorno de desarrollo interactivo para prototipar scrapers |

## 📁 Archivos

| Archivo | Tipo | Descripción |
|---|---|---|
| `EjemploScraping_FarmaciaCarrascosa.ipynb` | Notebook | Ejemplo completo de scraping sobre la web de Farmacias Carrascosa: extrae nombres, precios y URLs de productos de la sección de dietética |

## 🔒 Proyectos en Repositorio Privado

Los siguientes proyectos desarrollados en esta unidad se encuentran en repositorios privados y no forman parte de este repositorio público. Se mencionan aquí por su relevancia dentro del bloque temático:

### WebScraping_Mercadona
Proyecto de web scraping sobre el catálogo de productos de Mercadona. Implementa la extracción automatizada de datos de productos (nombre, precio, categoría) desde la plataforma de comercio electrónico de Mercadona, aplicando técnicas avanzadas de scraping y almacenamiento de datos.
> 🔐 Repositorio privado — código no disponible públicamente.

### WebScraping_KnowEats
Proyecto de extracción automatizada del catálogo de platos de KnowEats. Utiliza **undetected-chromedriver** y **Selenium** para navegar por el sitio dinámico, extrayendo información nutricional detallada, ingredientes y metadatos JSON-LD. Incluye un sistema de notificaciones por email con reportes de ejecución y adjuntos en formato CSV.
> 🔐 Repositorio privado — código no disponible públicamente.

## 🔗 Relación con otros temas

Esta unidad constituye el **punto de partida** del pipeline de Big Data. Los datos extraídos mediante scraping pueden posteriormente ser transportados con **Apache Kafka** (UD2) e indexados en **Elasticsearch** (UD3) para su búsqueda y análisis. Dominar la ingesta es requisito previo para comprender el flujo completo del dato.
