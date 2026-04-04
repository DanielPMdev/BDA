from confluent_kafka import Consumer, KafkaError, KafkaException
import sys

conf = {'bootstrap.servers': 'localhost:9092',
        'group.id': 'foo',
        'auto.offset.reset': 'earliest'
        }

consumer = Consumer(conf)

running = True


def msg_process(msg):
    print("Topic: %s, Partition: [%d], Offset: %d" % (msg.topic(), msg.partition(), msg.offset()))
    print(f"Mensaje recibido: {msg.value().decode('utf-8')}")

def basic_consume_loop(consumer, topics):
    try:
        consumer.subscribe(topics)

        while running:
            msg = consumer.poll(timeout=1.0)
            if msg is None:
                print("Esperando mensajes...")
                continue

            if msg.error():
                if msg.error().code() == KafkaError._PARTITION_EOF:
                    # End of partition event
                    sys.stderr.write('%% %s [%d] reached end at offset %d\n' %
                                     (msg.topic(), msg.partition(), msg.offset()))
                elif msg.error():
                    raise KafkaException(msg.error())
            else:
                msg_process(msg)
    finally:
        # Close down consumer to commit final offsets.
        consumer.close()

def shutdown():
    running = False


if __name__ == '__main__':
    topics = ["nuevo-topic"]
    basic_consume_loop(consumer, topics)