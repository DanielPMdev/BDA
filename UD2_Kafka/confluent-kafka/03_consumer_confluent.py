#!/usr/bin/env python

# https://developer.confluent.io/get-started/python/#build-producer

from confluent_kafka import Consumer, KafkaError
import random

if __name__ == '__main__':

    config = {
        'bootstrap.servers': '192.168.50.120:9092',
        'group.id': f'grup-consumidor-vendes-{random.randint(1000, 9999)}',  # ← ID únic cada cop per no tindre el problema de tornar a executar i haver de reiniciar l'offset --reset-offsets --to-earliest
        'auto.offset.reset': 'earliest' # ← Lee desde el primer mensaje disponible, es OPCIONAL pero recomendado, puede ser 'earliest' o 'latest'
    } # Espera confirmación de todos los brokers

    consumer = Consumer(config)

    # Subscribe to topic
    topic = "vendes"
    consumer.subscribe([topic])

    # Poll for new messages from Kafka and print them.
    try:
        while True:
            msg = consumer.poll(1.0) # Si no hay mensajes → espera hasta 1 segundo y retorna None
            if msg is None:
                # Durante la espera va a iterar varias veces ya que el consumidor tiene que 1º. Unirse a grupo de consumidores en el servidor, 2º. Hacer rebalanceo de particiones, 3º. Recibir la asignación de qué particiones leer.
                print("Esperant...")
            elif msg.error():
                if msg.error().code() == KafkaError._PARTITION_EOF:
                    # Caso NORMAL - fin de mensajes en partición
                    print("Fi de missatges en partició")
                    continue
                else:
                    # Error REAL - terminar ejecución
                    print(f'Error crític: {msg.error()}')
                    continue # continua funcionan per seguir rebent info. Es podría usar break
                    # Usaremos break cuando gestionemos datos críticos: Transacciones, órdenes de compra, datos financieros.
                    # Usaremos continue cuando gestionemos datos NO críticos: Métricas, logs, analytics donde perder datos es aceptable.
            else:
                print("Consumit event del topic {topic}: clau = {key:12} valor = {value:12}".format(
                    topic=msg.topic(), key=msg.key().decode('utf-8'), value=msg.value().decode('utf-8')))
    except KeyboardInterrupt: # l'usuari polsà Ctrl+C - per eixir "netament"
        pass
    finally:
        # Tanca correctament - allibera recursos i commitea offset
        consumer.close()
