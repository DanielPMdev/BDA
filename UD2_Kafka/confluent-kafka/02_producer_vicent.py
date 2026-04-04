#!/usr/bin/env python

# https://developer.confluent.io/get-started/python/#build-producer
# Este código simula un sistema de ventas donde se registran transacciones de usuarios comprando productos aleatorios,
# Genera 20 mensajes aleatorios de ventas y los envía a un topic de Kafka llamado "vendes".

# La libreria choice para seleccionar elementos aleatorios de una lista.
from random import choice
from confluent_kafka import Producer

if __name__ == '__main__':

    config = {'bootstrap.servers': 'localhost:9092', 'acks': 'all'} # Espera confirmación de todos los brokers

    # Create Producer instance
    producer = Producer(config)

    # Optional per-message delivery callback (triggered by poll() or flush()) when a message has been successfully delivered or permanently failed delivery (after retries).
    def delivery_callback(err, msg):
        if err:
            print('ERROR: Entrega fallida: {}'.format(err))
        else:
            print("Enviat event al topic '{topic}': clau = '{key:12}' valor = '{value:12}'".format(
                topic=msg.topic(), key=msg.key().decode('utf-8'), value=msg.value().decode('utf-8')))

    # Produce data by selecting random values from these lists.
    topic = "vendes"
    user_ids = [
    'eabara', 'jsmith', 'sgarcia', 'jbernard', 'htanaka', 'awalther',
    'mllobell', 'pmoncada', 'rblasco', 'cserrano', 'lpuig', 'amartí',
    'vferrando', 'tmarí', 'jvives', 'mquiles', 'snavarro', 'dginer',
    'fmontesinos', 'abellver', 'mpeiró', 'rvalldecabres', 'jcatalà'
]

    products = [
    'llibre', 'rellotge despertador', 'samarreta', 'targeta regalo', 'piles',
    'taronja', 'cistella d’espart', 'all i oli', 'paella', 'horxata',
    'fartons', 'coca de llandeta', 'ceràmica de Manises', 'espardenya',
    'vi de Requena', 'turrón de Jijona', 'figues albacor', 'meló d’Alger',
    'arròs de València', 'xufa', 'manta valenciana', 'ventilador de sobiró'
]

    for _ in range(20):
        user_id = choice(user_ids) # Selecciona un usuario aleatorio
        product = choice(products) # Selecciona un producto aleatorio
        producer.produce(topic, product, user_id, callback=delivery_callback) # .produce registra cual será la función callback pero no la invoca

        # Siempre debes llamar .poll() después de .produce() para que el cliente pueda procesar las confirmaciones ACKs de los brokers. Y lo hacemos dentro del for y no fuera para procesar por cada .produce()
        producer.poll(0) # pasamos el timeout de espera de mensaje, con 0, no espera, no bloquea, priorizamos velocidad y no importa pérdida de mensaje. Si no pasamos valor .poll(), espera indefinidamente, esto lo haremos si los mensajes son críticos y SÍ o SÍ necesitamos confirmación.
         # .poll(0) Solo procesa ACKs INMEDIATAMENTE disponibles. En este punto, es probable que NINGÚN callback se haya ejecutado porque los ACKs del broker no han llegado tan rápido.

    # Bloquea el script hasta que todos los mensajes sean entregados a Kafka. Esto garantiza que no se termine el programa antes de que los mensajes se envíen correctamente.
    producer.flush() # En el caso de haber usado .poll() no haría falta .flush() ya que .poll() bloquea el proceso hasta que llega la confirmación de ACK.
