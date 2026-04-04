from confluent_kafka import Producer, Consumer
import json
import time

def final_resilience_test():
    print("🧪 TEST FINAL DE RESILIENCIA")
    print("=" * 45)
    
    # 1. Producir mensajes finales
    producer = Producer({
        'bootstrap.servers': '192.168.208.105:9092,192.168.208.112:9092,192.168.208.111:9092',
        'acks': 'all'
    })
    
    test_message = {
        'test': 'resiliencia_final',
        'timestamp': time.time(),
        'mensaje': 'Cluster recuperado exitosamente'
    }
    
    producer.produce('test-equipo', json.dumps(test_message))
    producer.flush()
    print("✅ Mensaje de test producido")
    
    # 2. Consumir para verificar
    consumer = Consumer({
        'bootstrap.servers': '192.168.208.105:9092,192.168.208.112:9092,192.168.208.111:9092',
        'group.id': 'test-final',
        'auto.offset.reset': 'earliest'
    })
    
    consumer.subscribe(['test-equipo'])
    
    msg = consumer.poll(10.0)
    if msg:
        print(f"✅ Mensaje consumido: {msg.value().decode('utf-8')}")
        consumer.commit()
    else:
        print("❌ No se pudo consumir mensaje")
    
    consumer.close()
    print("🎉 Test de resiliencia COMPLETADO")

if __name__ == "__main__":
    final_resilience_test()
