from confluent_kafka import Consumer, KafkaError, KafkaException
import sys
import json

# --- Configuración General ---
KAFKA_BROKERS = {'192.168.208.105:9092,192.168.208.112:9092,192.168.208.111:9092'} 
TOPIC_NAME = "Daniel"

# Usamos una variable global para controlar el bucle de consumo
running = True


# --- 1. Configuración del Consumidor ---
conf = {
    'bootstrap.servers': KAFKA_BROKERS,
    'group.id': 'consumidor-grupo-daniel', # Debe ser un ID único para el grupo de consumidores
    'auto.offset.reset': 'earliest',      # Empezar a leer desde el inicio del topic (si no hay offset guardado)
    'enable.auto.commit': True,           # Permitir que el consumidor guarde su progreso automáticamente
    'auto.commit.interval.ms': 5000       # Guardar el offset cada 5 segundos
}

# Inicialización del Consumidor
consumer = Consumer(conf)


# --- 2. Función de Procesamiento de Mensajes ---
def procesar_mensaje(msg):
    """
    Decodifica el valor del mensaje (JSON) y lo imprime de forma estructurada.
    """
    try:
        # Decodificar de bytes a string y luego de JSON a diccionario
        valor = json.loads(msg.value().decode('utf-8'))
        
        print("\n=============================================")
        print(f"MENSAJE RECIBIDO")
        print(f"| Topic: {msg.topic()} | Partición: [{msg.partition()}] | Offset: {msg.offset()}")
        print(f"| Clave: {msg.key().decode('utf-8') if msg.key() else 'N/A'}")
        
        # Imprimir el contenido estructurado
        print("-" * 45)
        print(f"| Contenido: {valor.get('contenido', 'N/A')}")
        print(f"| Mensaje N°: {valor.get('mensaje_num', 'N/A')}")
        print(f"| Broker Origen: {valor.get('broker_origen', 'N/A')}")
        print(f"| Timestamp: {valor.get('timestamp', 'N/A')}")
        print("=============================================")

    except json.JSONDecodeError:
        print(f"Mensaje no JSON: {msg.value().decode('utf-8')}")
    except Exception as e:
        print(f"Error al procesar el mensaje: {e}")


# --- 3. Bucle Principal de Consumo ---
def bucle_consumo_basico(consumer, topic):
    """
    Bucle infinito para consumir mensajes, manejando errores, EOF y mensajes None.
    """
    try:
        # Suscribirse al topic
        consumer.subscribe([topic])

        print(f"👂 Consumidor suscrito al topic '{topic}'. Presiona Ctrl+C para detener.")

        while running:
            # Poll espera mensajes por un máximo de 1.0 segundo.
            msg = consumer.poll(timeout=1.0)
            
            # --- Manejo de la Respuesta del Broker ---
            
            # Caso 1: msg es None (Timeout)
            if msg is None:
                # Ocurre si no hay mensajes disponibles en el broker después de 'timeout' segundos
                sys.stderr.write("...Esperando mensajes (Timeout)...\r")
                continue

            # Caso 2: Error (incluyendo EOF)
            if msg.error():
                error_code = msg.error().code()
                
                if error_code == KafkaError._PARTITION_EOF:
                    # El consumidor ha leído todos los mensajes en una partición (End of File)
                    # No es un error crítico, solo indica el final del log.
                    sys.stderr.write(f'>> [INFO] Partición {msg.partition()} del topic {msg.topic()} alcanzó el final en el offset {msg.offset()}\n')
                elif error_code == KafkaError.UNKNOWN_TOPIC_OR_PART:
                     # Error común si el topic no existe
                    raise KafkaException(f"Error de Kafka: Topic o Partición desconocida. Detalle: {msg.error()}")
                else:
                    # Otros errores de Kafka
                    raise KafkaException(msg.error())
            
            # Caso 3: Mensaje válido recibido
            else:
                procesar_mensaje(msg)

    except KeyboardInterrupt:
        sys.stderr.write('\nInterrupción detectada por el usuario. Deteniendo...\n')
    
    except KafkaException as e:
        sys.stderr.write(f'\nERROR CRÍTICO DE KAFKA: {e}\n')

    finally:
        # Cierre y commit final de offsets
        sys.stderr.write('Cerrando consumidor y commiteando offsets.\n')
        consumer.close()
        

# --- Ejecución Principal ---
if __name__ == '__main__':
    bucle_consumo_basico(consumer, TOPIC_NAME)