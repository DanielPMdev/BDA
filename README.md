# Big Data Aplicado

> 📚 Curso de Especialización en Inteligencia Artificial y Big Data  
> 🏫 IES Abastos (Valencia)

## 📖 Sobre esta asignatura

La asignatura **Big Data Aplicado** forma parte del Curso de Especialización en Inteligencia Artificial y Big Data impartido en el IES Abastos de Valencia. Su objetivo es proporcionar una visión práctica y completa del ciclo de vida del dato en entornos reales de Big Data. El itinerario cubre desde la **ingesta** de datos mediante técnicas de web scraping, pasando por el **transporte** en tiempo real con Apache Kafka, hasta el **almacenamiento, indexación y búsqueda** con Elasticsearch y el stack ELK (Logstash, Kibana, Beats). El recorrido se complementa con un taller de **análisis y visualización geoespacial** con QGIS sobre datos abiertos de la ciudad de Valencia, cerrando así el ciclo completo del dato: desde su origen hasta su explotación analítica.

## 🗂️ Estructura del repositorio

```
📦 Big Data Aplicado
 ┣ 📂 Taller Cátedra Valencia/
 ┃ ┣ 🗺️ BicisxDistrito.gpkg
 ┃ ┣ 🗺️ Mapa Disponibilidad ValenBici.qgz
 ┃ ┣ 📂 taller_catedra_dades_valencia/
 ┃ ┃ ┣ 📊 Datathon IES Abastos. 06-03-2026.pptx
 ┃ ┃ ┣ 📂 Ejercicio_taller/
 ┃ ┃ ┃ ┣ 🐍 valenbisi_huecos_2026.py
 ┃ ┃ ┃ ┣ 📋 librerias.txt
 ┃ ┃ ┃ ┣ 📂 geojson/
 ┃ ┃ ┃ ┗ 📂 mapas/
 ┃ ┃ ┗ 📂 Taller_IES_Abastos_SIG/
 ┃ ┃   ┗ 📊 Habitantes_Distritos.xlsx
 ┃ ┗ 📋 README.md
 ┣ 📂 UD1_WebScrapping/
 ┃ ┣ 📓 EjemploScraping_FarmaciaCarrascosa.ipynb
 ┃ ┗ 📋 README.md
 ┣ 📂 UD2_Kafka/
 ┃ ┣ ⚙️ docker-compose.yaml
 ┃ ┣ 🐚 IniciarKafka.sh
 ┃ ┣ 🐚 ComandosBasicos.sh
 ┃ ┣ 📄 04_Cluster_Kafka_y_Confluent_Kafka_Python.odt
 ┃ ┣ 📂 confluent-kafka/
 ┃ ┃ ┣ 🐍 01_topic.py
 ┃ ┃ ┣ 🐍 02_producer.py
 ┃ ┃ ┣ 🐍 02_producer_vicent.py
 ┃ ┃ ┣ 🐍 03_consumer.py
 ┃ ┃ ┣ 🐍 03_consumer_confluent.py
 ┃ ┃ ┣ 🐍 consumidor_equipo.py
 ┃ ┃ ┣ 🐍 daniel_topic_creator.py
 ┃ ┃ ┣ 🐍 productor_resiliente.py
 ┃ ┃ ┣ 🐍 health_checker.py
 ┃ ┃ ┣ 🐍 visualizar_distribucion.py
 ┃ ┃ ┗ 🐍 test_resiliencia_final.py
 ┃ ┗ 📋 README.md
 ┣ 📂 UD3_ElasticSearch/
 ┃ ┣ ⚙️ docker-compose.yml
 ┃ ┣ 📊 books.csv
 ┃ ┣ 📂 03.6_Clustering_Elasticsearch/
 ┃ ┣ 🗜️ 03.6_Clustering_Elasticsearch.tar.gz
 ┃ ┣ 📄 04.1_API_REST_estado_Preguntas.odt
 ┃ ┣ 📄 04.2_API_REST_indices_y_docs_Preguntas.odt
 ┃ ┣ 📂 ProductosElastic/
 ┃ ┣ 📂 Consultas Lucene y Kibana/
 ┃ ┣ 📂 Logstash/
 ┃ ┣ 📂 Beats/
 ┃ ┣ 📂 Kibana-tarea/
 ┃ ┣ 📂 pagina-de-busqueda-main/
 ┃ ┣ 🗜️ pagina-de-busqueda-main.zip
 ┃ ┣ 🗜️ Kibana_Tarea_2026.zip
 ┃ ┗ 📋 README.md
 ┗ 📋 README.md
```

> **Nota:** Los proyectos `WebScraping_Mercadona`, `WebScraping_KnowEats` y `LibreriaArcana_ElasticSearch` no están incluidos en este repositorio público. Consulta la sección [🔒 Proyectos en Repositorio Privado](#-proyectos-en-repositorio-privado) para más información.

## 📚 Bloques Temáticos

### 1. Taller Cátedra Valencia
📂 [`Taller Cátedra Valencia/`](./Taller%20C%C3%A1tedra%20Valencia/)

Taller práctico desarrollado con la Cátedra de Datos Abiertos del Ayuntamiento de Valencia (Datathon IES Abastos). Se centra en el análisis y la visualización geoespacial de datos de movilidad urbana, concretamente del sistema de bicicletas públicas ValenBici, combinando consumo de APIs, procesamiento con GeoPandas y visualización cartográfica.

**Conceptos clave:** `datos geoespaciales` · `GeoPackage` · `análisis urbano` · `APIs de datos abiertos`  
**Tecnologías:** `QGIS` · `Python` · `geopandas` · `matplotlib` · `contextily`

---

### 2. Web Scraping
📂 [`UD1_WebScrapping/`](./UD1_WebScrapping/)

Primera fase del pipeline de Big Data: la ingesta de datos. Se aprende a extraer información estructurada de páginas web mediante técnicas de scraping automatizado, utilizando peticiones HTTP, parsing HTML y selectores CSS para recopilar datos de comercios electrónicos.

**Conceptos clave:** `scraping` · `parsing HTML` · `automatización de ingesta` · `selectores CSS`  
**Tecnologías:** `Python` · `BeautifulSoup` · `requests` · `lxml`

---

### 3. Apache Kafka
📂 [`UD2_Kafka/`](./UD2_Kafka/)

Segunda fase del pipeline: transporte de datos en tiempo real. Se estudia la plataforma de mensajería distribuida Apache Kafka, desde la configuración de un broker con Docker hasta la programación de productores y consumidores en Python. Incluye prácticas avanzadas de clústeres multi-nodo, resiliencia, replicación y monitorización.

**Conceptos clave:** `broker` · `topic` · `producer` · `consumer` · `partición` · `réplica` · `streaming`  
**Tecnologías:** `Apache Kafka` · `Confluent Kafka` · `Docker` · `Python`

---

### 4. Elasticsearch & ELK Stack
📂 [`UD3_ElasticSearch/`](./UD3_ElasticSearch/)

Tercera fase del pipeline: almacenamiento, indexación, búsqueda y visualización. Se trabaja con todo el stack ELK: Elasticsearch para indexación y consultas (CRUD, Query DSL, clustering), Logstash para pipelines ETL con filtros avanzados (grok, geoip, mutate), Beats para recolección de logs y métricas, y Kibana para dashboards interactivos. Incluye un proyecto web de búsqueda en tiempo real.

**Conceptos clave:** `índice` · `mapping` · `Query DSL` · `pipeline ETL` · `dashboard` · `search template`  
**Tecnologías:** `Elasticsearch` · `Logstash` · `Kibana` · `Beats` · `Docker` · `HTML/JS`

---

## 🔒 Proyectos en Repositorio Privado

Los siguientes proyectos fueron desarrollados en el marco de esta asignatura pero se alojan en repositorios privados independientes:

| Proyecto | Unidad | Descripción |
|---|---|---|
| `WebScraping_Mercadona` | UD1 | Scraping del catálogo de productos de Mercadona. |
| `WebScraping_KnowEats` | UD1 | Extracción automatizada del catálogo de platos con Selenium y notificaciones por email. |
| `LibreriaArcana_ElasticSearch` | UD3 | Indexación y búsqueda sobre un catálogo de librería con Elasticsearch. |

> 🔐 El código de estos proyectos no está disponible públicamente.

## 🧰 Stack Tecnológico General

| Tecnología | Rol |
|---|---|
| Python | Lenguaje principal de scripting y desarrollo |
| Jupyter Notebook | Entorno de experimentación y prototipado |
| Apache Kafka | Mensajería distribuida y streaming de datos |
| Elasticsearch | Motor de búsqueda e indexación de documentos |
| Logstash | Ingesta y transformación de datos (pipelines ETL) |
| Kibana | Visualización, dashboards y Dev Tools |
| Beats (Filebeat, Metricbeat) | Agentes de recolección de logs y métricas |
| Docker / Docker Compose | Orquestación de entornos de desarrollo |
| QGIS | Análisis y visualización de datos geoespaciales |
| BeautifulSoup | Parsing HTML para web scraping |
| confluent-kafka | Cliente Python para Apache Kafka |
| geopandas / matplotlib | Procesamiento y visualización geoespacial |

## 🗺️ Orden de estudio recomendado

```mermaid
graph LR
    A[UD1 — Web Scraping<br/>Ingesta de datos] --> B[UD2 — Apache Kafka<br/>Transporte en tiempo real]
    B --> C[UD3 — Elasticsearch & ELK<br/>Indexación y búsqueda]
    C --> D[Taller Cátedra Valencia<br/>Análisis geoespacial]
```

1. **`UD1_WebScrapping`** — Ingesta de datos desde la web
2. **`UD2_Kafka`** — Transporte y streaming de datos en tiempo real
3. **`UD3_ElasticSearch`** — Almacenamiento, indexación y búsqueda
4. **`Taller Cátedra Valencia`** — Aplicación práctica con datos reales

## 📝 Notas

- Los materiales de esta asignatura son de carácter educativo.
- Algunos entornos requieren **Docker** para su ejecución. Consulta el `docker-compose.yml` de cada unidad para los detalles de despliegue.
- Los archivos comprimidos (`.tar.gz`, `.zip`) contienen datasets de práctica o copias de seguridad de proyectos y pueden requerir descompresión previa.
- Los archivos `.odt` y `.docx` contienen documentación, guías y actividades que complementan los materiales prácticos.
