# Elasticsearch & ELK Stack — Indexación, Búsqueda y Visualización

> Asignatura: Big Data Aplicado  
> Curso de Especialización en Inteligencia Artificial y Big Data

## 📌 Descripción

Esta unidad didáctica cubre el **stack ELK** (Elasticsearch, Logstash, Kibana) y Beats como solución integrada para la indexación, búsqueda, ingesta y visualización de datos. Se trabaja desde los fundamentos de Elasticsearch —operaciones CRUD, Query DSL, clustering multi-nodo— hasta el uso de Logstash para pipelines de transformación, Filebeat y Metricbeat para la recolección de métricas y logs, y Kibana para la creación de dashboards y la exploración de datos. Incluye un proyecto web de búsqueda sobre un índice de blogs de Elastic.

## 🎯 Objetivos de Aprendizaje

- Comprender la arquitectura de Elasticsearch: índices, documentos, mappings, shards y réplicas.
- Realizar operaciones CRUD sobre documentos mediante la API REST de Elasticsearch.
- Construir consultas avanzadas con Query DSL: `match`, `match_phrase`, `bool`, operadores (`must`, `should`, `must_not`).
- Configurar un clúster Elasticsearch multi-nodo para alta disponibilidad.
- Implementar pipelines de ingesta con Logstash: filtros `mutate`, `grok`, `geoip`, `date` y `cidr`.
- Desplegar agentes Filebeat y Metricbeat para la recolección automatizada de logs y métricas del sistema.
- Crear dashboards y visualizaciones interactivas en Kibana a partir de datos indexados.
- Desarrollar una página web de búsqueda que consume la API REST de Elasticsearch con search templates.

## 🧠 Contenidos

### Fundamentos de Elasticsearch

#### Operaciones CRUD y API REST
La sesión de productos (`ProductosElastic/sesión_productos.txt`) documenta el ciclo completo de operaciones sobre un índice:
- **CREATE** (`PUT`): Inserción de documentos con campos `sku`, `nombre`, `descripción` y `precio`.
- **READ** (`GET`): Consulta de documentos individuales y búsquedas sobre el índice.
- **UPDATE** (`POST _update`): Modificación parcial de campos.
- **DELETE** (`DELETE`): Eliminación de documentos.

#### Query DSL (Domain Specific Language)
Se trabajan las siguientes técnicas de búsqueda:
- **`match`**: Búsqueda por términos con operadores `OR` / `AND` y `minimum_should_match`.
- **`match_phrase`**: Búsqueda de frases exactas.
- **`bool`**: Combinación de cláusulas `must` (AND obligatorio), `should` (OR / boost de relevancia), `must_not` (exclusión) y `filter`.
- **`boost`**: Multiplicación del score de relevancia para priorizar resultados.

### Clustering de Elasticsearch

El directorio `03.6_Clustering_Elasticsearch/` contiene la configuración para un clúster de 3-4 nodos:
- Archivos `elasticsearch_nodo_X.yml` con configuración de `cluster.name`, `node.name`, `discovery.seed_hosts` y `cluster.initial_master_nodes`.
- Documentación teórica sobre clustering y actividades de preguntas.

### Logstash — Ingesta y Transformación

El directorio `Logstash/` incluye una guía paso a paso (`guia_logstash.md`) que cubre 8 fases progresivas:

| Fase | Concepto | Descripción |
|---|---|---|
| 1-2 | Instalación | Java y Logstash en Linux |
| 3 | Pipeline básico | `stdin → stdout` para verificar el funcionamiento |
| 4 | Lectura de ficheros | Input `file` con codec JSON |
| 5 | Filtro `mutate` | Eliminar campos (`@version`), limpiar cadenas (`gsub`) |
| 6 | Control de flujo | Sentencias `if/else` para clasificar registros (proveedor vs. cliente) |
| 7 | Filtro `grok` | Parseo de texto libre con patrones predefinidos |
| 8 | Filtro `geoip` + `cidr` | Geolocalización de IPs públicas y detección de IPs privadas |

El archivo `reto_avanzado.conf` combina todos los filtros en un pipeline completo con 5 retos:
1. Descarte de datos basura (`drop`)
2. Limpieza, casteo de tipos y detección de anomalías (importes negativos → `posible_fraude`)
3. Enriquecimiento de red con GeoIP
4. Sincronización temporal con `date`
5. Parsing de errores de transacción con `grok`

### Beats — Recolección de Datos

#### Filebeat
Documentación (`05.2_Filebeat.odt` / `.docx`) sobre la configuración de Filebeat para enviar logs de Apache a Elasticsearch, con un conjunto de 19 archivos `access.log` como datos de práctica.

#### Metricbeat
Guía de práctica (`05.3_Metricbeat_Alumnado.odt`) para desplegar Metricbeat y recolectar métricas del sistema operativo y servicios.

### Consultas Lucene y Kibana

El directorio `Consultas Lucene y Kibana/` contiene un taller práctico con 4 datasets NDJSON para importar en Kibana y practicar consultas:

| Dataset | Descripción |
|---|---|
| `1- libros-mas-vendidos.ndjson` | Libros más vendidos de la historia (título, autor, idioma, año, ventas) |
| `2 - torres-mas-altas-del-mundo.ndjson` | Rascacielos más altos del mundo (nombre, ciudad, altura, año, geopoint) |
| `3 - corredores-100m-mas-rapidos.ndjson` | Récords de 100m lisos (atleta, tiempo, país, geopoint) |
| `4 - highest-grossing-animated-films.ndjson` | Películas animadas más taquilleras (título, ingresos, año) |

### Kibana — Dashboards y Visualización

El directorio `Kibana-tarea/` contiene una tarea completa de análisis de logs Apache en Kibana:
- `Kibana-Tarea.pdf`: Enunciado con instrucciones para crear dashboards.
- `mapping.txt` e `ingest_pipeline.txt`: Definición del mapping del índice y pipeline de procesamiento (grok para Apache Combined Log, geoip para geolocalización y conversión de tipos).
- Datasets de logs Apache organizados en `apachelogs/` y `datasets_Kibana-Tarea/`.

### Página Web de Búsqueda

El directorio `pagina-de-busqueda-main/` implementa una página web funcional de búsqueda sobre un índice de blogs:
- `busqueda.html`: Interfaz de búsqueda con Bootstrap que consume la API REST de Elasticsearch en tiempo real (búsqueda `onkeyup`).
- `code`: Queries de search templates con Mustache: `match`, `bool` con `should` + `boost`, y `highlight`.
- `blogs_fixed.csv` / `blogs_tmp.csv`: Datasets de blogs de ingenieros de Elastic (columnas: `title`, `seo_title`, `url`, `author`, `publish_date`, `category`, `content`).
- `cors_update_elasticsearch.yml`: Configuración CORS para permitir peticiones desde el navegador.
- `04.4_Data_import_Dev_Tools_API_Rest_Web.odt`: Guía paso a paso para importar datos, crear search templates y configurar la web.
- `primeros_busquedas_elasticsearch.pdf`: Material teórico sobre búsquedas en Elasticsearch.

## 🛠️ Tecnologías y Librerías

| Herramienta | Uso en este tema |
|---|---|
| Elasticsearch 7.17 | Motor de búsqueda e indexación de documentos |
| Kibana 7.17 | Visualización de datos, dashboards y Dev Tools |
| Logstash | Ingesta, transformación y carga de datos (pipelines ETL) |
| Filebeat | Agente de recolección y envío de logs a Elasticsearch |
| Metricbeat | Agente de recolección de métricas del sistema |
| Docker / Docker Compose | Orquestación de Elasticsearch y Kibana en contenedores |
| HTML / JavaScript / Bootstrap | Página web de búsqueda con interfaz responsive |
| jQuery / Mustache.js | Renderizado de resultados y plantillas de búsqueda |

## 📁 Archivos

| Archivo | Tipo | Descripción |
|---|---|---|
| `docker-compose.yml` | Docker Compose | Despliegue de Elasticsearch 7.17 y Kibana 7.17 |
| `books.csv` | Dataset | Catálogo de ~271.000 libros con ISBN, título, autor, año, editorial e imágenes (~77 MB) |
| `Password Elastic` | Credenciales | Contraseña del superusuario `elastic` para la instancia local |
| **ProductosElastic/** | | |
| `sesión_productos.txt` | Consultas ES | Sesión completa de CRUD y Query DSL sobre un índice de productos |
| **03.6_Clustering_Elasticsearch/** | | |
| `03.6_Clustering_Elasticsearch.pdf` | Apuntes | Material teórico sobre clustering de Elasticsearch |
| `03.6_Clustering_Elasticsearch.tar.gz` | Comprimido | Versión comprimida del directorio de clustering |
| `04.3_Actividad_Preguntas.odt` | Actividad | Actividad de preguntas sobre API REST e índices |
| `04.3_Actividad_Preguntas_DanielPorrasMorales.docx` | Entrega | Respuestas del alumno a la actividad |
| `elasticsearch_nodo_1.yml` | Configuración | Config del nodo 1 del clúster ES |
| `elasticsearch_nodo_2.yml` | Configuración | Config del nodo 2 del clúster ES |
| `elasticsearch_nodo_3.yml` | Configuración | Config del nodo 3 del clúster ES |
| **Logstash/** | | |
| `guia_logstash.md` | Guía | Guía completa de instalación y uso de Logstash (8 fases) |
| `06.2_Instalación_y_Funciones.pdf` | Apuntes | Material teórico sobre instalación y funciones de Logstash |
| `06.2_Instalación_y_Funciones_Actividades.pdf` | Actividad | Actividades prácticas sobre Logstash |
| `reto_avanzado.conf` | Config Logstash | Pipeline avanzado con 5 retos: drop, mutate, geoip, date, grok |
| `datos_ventas_avanzado.json` | Dataset | Datos de ventas con IPs, fechas y errores para el reto avanzado |
| **Beats/** | | |
| `05.2_Filebeat.odt` / `.docx` | Documentación | Guía de configuración de Filebeat para logs Apache |
| `05.3_Metricbeat_Alumnado.odt` | Documentación | Guía de práctica de Metricbeat |
| `apache_logs/` | Logs | 19 archivos `access.log` para prácticas con Filebeat |
| `apache_logs.tar.gz` | Comprimido | Versión comprimida de los logs de Apache |
| **Consultas Lucene y Kibana/** | | |
| `Kibana-Taller.pdf` | Apuntes | Enunciado del taller de consultas en Kibana |
| `*.ndjson` (x4) | Datasets | 4 datasets NDJSON para importar en Kibana (libros, torres, corredores, películas) |
| **Kibana-tarea/** | | |
| `Kibana-Tarea.pdf` | Tarea | Enunciado de la tarea de dashboards con logs Apache |
| `mapping.txt` | Mapping ES | Definición del mapping para el índice de logs Apache (geoip, bytes, timestamp) |
| `ingest_pipeline.txt` | Pipeline ES | Pipeline de ingest: grok (Apache Combined), geoip, date, convert |
| `apachelogs/` | Logs | 10 archivos de logs Apache para la tarea |
| `datasets_Kibana-Tarea/` | Logs | Datasets adicionales con mapping y logs unidos |
| **pagina-de-busqueda-main/** | | |
| `busqueda.html` | Página web | Interfaz de búsqueda sobre blogs de Elastic con Bootstrap y jQuery |
| `code` | Consultas ES | Search templates con Mustache, consultas `bool` con `boost` y `highlight` |
| `blogs_fixed.csv` | Dataset | ~355 KB de blogs de ingenieros de Elastic (título, autor, fecha, contenido) |
| `blogs_tmp.csv` | Dataset | Dataset temporal de blogs (~367 KB) |
| `cors_update_elasticsearch.yml` | Configuración | Configuración CORS para acceso desde navegador |
| `04.4_Data_import_Dev_Tools_API_Rest_Web.odt` | Guía | Guía de importación de datos y configuración de la web |
| `primeros_busquedas_elasticsearch.pdf` | Apuntes | Material teórico sobre primeras búsquedas en Elasticsearch |
| `elastic.jpg` | Imagen | Logo de Elastic para la cabecera de la web |
| `pagina-de-busqueda-main.zip` | Comprimido | Versión comprimida del proyecto de página de búsqueda |
| `Kibana_Tarea_2026.zip` | Comprimido | Versión comprimida de la tarea de Kibana |
| **04.1_API_REST_estado_Preguntas.odt** | Actividad | Preguntas sobre la API REST de Elasticsearch (estado del clúster) |
| **04.2_API_REST_indices_y_docs_Preguntas.odt** | Actividad | Preguntas sobre gestión de índices y documentos con la API REST |

## 🐳 Entorno Docker

El `docker-compose.yml` levanta dos servicios:

| Servicio | Imagen | Puerto | Descripción |
|---|---|---|---|
| `es01-test` | `elasticsearch:7.17.29` | 9200, 9300 | Nodo Elasticsearch en modo single-node |
| `kib01-test` | `kibana:7.17.29` | 5601 | Kibana conectado a Elasticsearch |

```bash
# Crear la red externa necesaria
docker network create elastic

# Levantar los servicios
docker compose up -d
```

> **Nota:** Ambos servicios están vinculados a `127.0.0.1` (localhost). Elasticsearch escucha en el puerto **9200** y Kibana en el **5601**. Se requiere crear previamente la red Docker `elastic`.

## 🔒 Proyectos en Repositorio Privado

Los siguientes proyectos desarrollados en esta unidad se encuentran en repositorios privados y no forman parte de este repositorio público. Se mencionan aquí por su relevancia dentro del bloque temático:

### LibreriaArcana_ElasticSearch
Proyecto de indexación y búsqueda avanzada sobre un catálogo de librería con Elasticsearch. Implementa un sistema completo de gestión de libros con mappings personalizados, búsquedas full-text, filtros por categoría y autor, y una interfaz web para explorar el catálogo. Utiliza Elasticsearch como motor de búsqueda y Python para la indexación y gestión de datos.
> 🔐 Repositorio privado — código no disponible públicamente.

## 🔗 Relación con otros temas

Esta unidad constituye la **tercera fase** del pipeline de datos. Los datos ingestados mediante scraping (UD1) y transportados con Kafka (UD2) encuentran aquí su destino: Elasticsearch para indexación y búsqueda, Logstash para transformación, Beats para recolección automatizada y Kibana para visualización. El Taller Cátedra Valencia complementa esta unidad con el análisis geoespacial de datos reales.
