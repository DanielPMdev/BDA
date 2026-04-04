# Apache Kafka — Mensajería Distribuida y Streaming de Datos

> Asignatura: Big Data Aplicado  
> Curso de Especialización en Inteligencia Artificial y Big Data

## 📌 Descripción

Esta unidad didáctica cubre la plataforma de mensajería distribuida **Apache Kafka**, pieza clave en arquitecturas de Big Data para el transporte y procesamiento de datos en tiempo real. Se trabaja desde la instalación y configuración de un broker Kafka en modo KRaft (sin ZooKeeper), pasando por la gestión de topics, producers y consumers mediante la CLI, hasta la programación de clientes Python con la librería `confluent-kafka`. El bloque incluye prácticas avanzadas sobre clústeres multi-nodo, resiliencia, replicación y monitorización.

## 🎯 Objetivos de Aprendizaje

- Comprender la arquitectura de Apache Kafka: brokers, topics, particiones, réplicas y offsets.
- Configurar y desplegar un broker Kafka con Docker y en modo KRaft (sin ZooKeeper).
- Administrar topics, producers y consumers desde la línea de comandos de Kafka.
- Implementar productores y consumidores en Python con la librería `confluent-kafka`.
- Diseñar un sistema resiliente con replicación, ACKs y grupos de consumidores en un clúster multi-broker.
- Monitorizar la salud de un clúster Kafka y analizar la distribución de particiones.

## 🧠 Contenidos

### Arquitectura de Kafka

Kafka funciona como un sistema de mensajería distribuido basado en un log de eventos. Los conceptos fundamentales son:

- **Broker**: Servidor Kafka que almacena datos y sirve a clientes.
- **Topic**: Canal lógico donde se publican y consumen mensajes.
- **Partición**: División de un topic que permite paralelismo y escalabilidad.
- **Réplica**: Copia de una partición en otro broker para tolerancia a fallos.
- **Offset**: Posición de un mensaje dentro de una partición.
- **Consumer Group**: Conjunto de consumidores que se reparten las particiones de un topic para consumo paralelo.

### Configuración y Despliegue con Docker

El archivo `docker-compose.yaml` despliega un broker Kafka con la imagen oficial `apache/kafka:latest` en modo KRaft (controlador y broker integrados), con 3 particiones por defecto y replicación configurada en factor 1.

### Comandos Básicos de Kafka (CLI)

El script `ComandosBasicos.sh` documenta exhaustivamente los comandos de administración de Kafka:

- **Topics**: Crear, listar, describir y eliminar topics. Configurar particiones y factor de replicación.
- **Producers**: Producir mensajes simples y con claves (`key:value`). Configurar `acks` para control de durabilidad.
- **Consumers**: Consumir mensajes en tiempo real, desde el inicio (`--from-beginning`), con formato detallado (timestamp, key, partition).
- **Consumer Groups**: Crear grupos, monitorizar offsets, resetear posiciones y analizar distribución de carga.
- **Herramientas de monitorización**: Referencias a herramientas open source (Kafdrop, Kafka UI, Kowl) y de pago (Datadog, Redpanda, New Relic, Kadeck).

### Programación con confluent-kafka (Python)

El directorio `confluent-kafka/` contiene un conjunto progresivo de scripts Python:

| Script | Propósito |
|---|---|
| `01_topic.py` | Creación programática de topics con `AdminClient` y `NewTopic` |
| `02_producer.py` | Productor básico con callback de confirmación (`acked`) |
| `02_producer_vicent.py` | Productor avanzado: genera 20 ventas aleatorias, gestión de ACKs con `poll()` y `flush()` |
| `03_consumer.py` | Consumidor básico con bucle de polling, gestión de errores y `KafkaError._PARTITION_EOF` |
| `03_consumer_confluent.py` | Consumidor avanzado estilo Confluent con ID de grupo aleatorio y gestión de errores críticos vs. no críticos |
| `daniel_topic_creator.py` | Creación de topic con factor de replicación 3 en clúster multi-broker |
| `productor_resiliente.py` | Productor con `acks=all`, mensajes JSON estructurados, control de `BufferError` y reintentos |
| `consumidor_equipo.py` | Consumidor de equipo: deserialización JSON, impresión estructurada, gestión de `UNKNOWN_TOPIC_OR_PART` |
| `health_checker.py` | Monitor de salud del clúster: verifica brokers conectados, estado de particiones ISR y accesibilidad |
| `visualizar_distribucion.py` | Análisis de distribución de particiones por broker: réplicas, ISR y balance de carga |
| `test_resiliencia_final.py` | Test de resiliencia end-to-end: produce y consume un mensaje para verificar recuperación del clúster |

## 🛠️ Tecnologías y Librerías

| Herramienta | Uso en este tema |
|---|---|
| Apache Kafka | Plataforma de mensajería distribuida y streaming |
| Docker / Docker Compose | Despliegue containerizado del broker Kafka |
| confluent-kafka (Python) | Librería cliente para producir, consumir y administrar Kafka desde Python |
| Python | Lenguaje principal para scripts de productores, consumidores y monitorización |
| Bash | Scripts de administración y comandos de la CLI de Kafka |

## 📁 Archivos

| Archivo | Tipo | Descripción |
|---|---|---|
| `docker-compose.yaml` | Docker Compose | Despliegue de un broker Kafka en modo KRaft con imagen `apache/kafka:latest` |
| `IniciarKafka.sh` | Script Bash | Comandos para crear un clúster, formatear almacenamiento e iniciar Kafka en modo nativo |
| `ComandosBasicos.sh` | Script Bash | Referencia exhaustiva de comandos CLI: topics, producers, consumers, consumer groups y herramientas de monitorización |
| `04_Cluster_Kafka_y_Confluent_Kafka_Python.odt` | Documentación | Guía teórica sobre clústeres Kafka y programación con Confluent Kafka en Python |
| `confluent-kafka/01_topic.py` | Script Python | Creación de topics con la API de administración |
| `confluent-kafka/02_producer.py` | Script Python | Productor básico con callback de ACK |
| `confluent-kafka/02_producer_vicent.py` | Script Python | Productor avanzado con ventas aleatorias y gestión de ACKs |
| `confluent-kafka/03_consumer.py` | Script Python | Consumidor con bucle de polling y gestión de errores |
| `confluent-kafka/03_consumer_confluent.py` | Script Python | Consumidor estilo Confluent con ID de grupo dinámico |
| `confluent-kafka/consumidor_equipo.py` | Script Python | Consumidor estructurado para trabajo en equipo multi-broker |
| `confluent-kafka/daniel_topic_creator.py` | Script Python | Creación de topic con replicación 3 en clúster distribuido |
| `confluent-kafka/productor_resiliente.py` | Script Python | Productor con resiliencia: `acks=all`, JSON y control de buffer |
| `confluent-kafka/health_checker.py` | Script Python | Monitor de salud del clúster con verificación periódica |
| `confluent-kafka/visualizar_distribucion.py` | Script Python | Análisis de distribución de particiones y balance entre brokers |
| `confluent-kafka/test_resiliencia_final.py` | Script Python | Test end-to-end de resiliencia del clúster |

## 🐳 Entorno Docker

El `docker-compose.yaml` levanta un único servicio:

| Servicio | Imagen | Puerto | Descripción |
|---|---|---|---|
| `broker` | `apache/kafka:latest` | 9092 | Broker Kafka en modo KRaft (controlador + broker), red host |

```bash
docker compose up -d
```

> **Nota:** El broker se configura en `network_mode: host` y anuncia la IP `192.168.208.112:9092`. Ajusta `KAFKA_ADVERTISED_LISTENERS` a la IP de tu máquina antes de iniciar.

## 🚀 Cómo ejecutar

```bash
# Instalar la librería cliente de Kafka para Python
pip install confluent-kafka

# Ejemplo: Crear un topic
python confluent-kafka/01_topic.py

# Ejemplo: Producir mensajes
python confluent-kafka/02_producer.py

# Ejemplo: Consumir mensajes (se queda en bucle esperando)
python confluent-kafka/03_consumer.py
```

## 🔗 Relación con otros temas

Esta unidad es la **segunda fase** del pipeline de datos. Los datos ingestados mediante web scraping (UD1) pueden ser transportados en tiempo real a través de Kafka hacia sistemas de almacenamiento e indexación como **Elasticsearch** (UD3). Kafka actúa como el sistema nervioso central que conecta las fuentes de datos con los destinos de procesamiento.
