from confluent_kafka import Producer
import json
from datetime import datetime
import time

# --- Configuración del Productor ---
KAFKA_BROKERS = {'192.168.208.105:9092,192.168.208.112:9092,192.168.208.111:9092'} 
TOPIC_NAME = "Daniel"
NUM_MENSAJES = 10

# ID de Broker
BROKER_ID = 2

conf = {
    'bootstrap.servers': KAFKA_BROKERS,
    # El valor 'all' (o -1) requiere la confirmación de todos los ISRs (In-Sync Replicas)
    # antes de considerar la escritura como exitosa, haciéndolo más resiliente.
    'acks': 'all',
}

# Inicialización del Productor
productor = Producer(conf)

# --- Función Callback para el control de ACKs ---
def entrega_confirmada(err, msg):
    """
    Función de callback llamada cuando el mensaje es entregado (o falla la entrega).
    Contiene la lógica de control de ACKs.
    """
    if err is not None:
        print(f"Fallo en la entrega del mensaje (Key: {msg.key()}): {err}")
    else:
        print(f"Entrega confirmada. Topic: {msg.topic()} | Partition: {msg.partition()} | Offset: {msg.offset()}")


# --- Lógica de Producción Principal ---
print(f"Iniciando Productor Resiliente. Enviar {NUM_MENSAJES} mensajes al topic '{TOPIC_NAME}'...")

for i in range(1, NUM_MENSAJES + 1):
    try:
        # 1. Definir la estructura del mensaje (se usa json.dumps para serializar el dict)
        message = {
            'broker_origen': BROKER_ID,
            'mensaje_num': i,
            'timestamp': datetime.now().isoformat(),
            'contenido': f'Mensaje {i} desde Broker {BROKER_ID}'
        }
        
        # El key se usa para garantizar que mensajes relacionados vayan a la misma partición.
        key = f'key-{i % 3}' 
        
        # Convertir el diccionario a una cadena JSON para enviarlo
        value = json.dumps(message)

        # 2. Llamada asíncrona a produce
        productor.produce(
            topic=TOPIC_NAME,
            key=key,
            value=value.encode('utf-8'),
            callback=entrega_confirmada
        )
        
        # 3. Llamar a poll() periódicamente para procesar eventos y callbacks pendientes.
        # Esto es crucial para que la función 'entrega_confirmada' se ejecute.
        productor.poll(0)
        
        time.sleep(0.1) # Pausa opcional para evitar inundar el broker

    except BufferError:
        # Ocurre si la cola de envío interna está llena
        print("\n⚠️ Buffer lleno. Esperando...")
        productor.poll(1) # Esperar un poco más para liberar el buffer
        i -= 1 # Reintentar el mensaje actual
        continue
    except Exception as e:
        print(f"\n🛑 Error inesperado al producir mensaje {i}: {e}")
        break


# Esperar a que todos los mensajes en cola se envíen y sus ACKs se procesen
# (o hasta un máximo de 5 segundos).
print("\n⏳ Esperando la confirmación de los mensajes restantes...")
productor.flush(5) 

print(f"🏁 Producción finalizada. Total de mensajes intentados: {NUM_MENSAJES}")