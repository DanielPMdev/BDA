from confluent_kafka import Producer

conf = {'bootstrap.servers': 'localhost:9092'}

producer = Producer(conf)

topic = "nuevo-topic"

def acked(err, msg):
    if err is not None:
        print("Failed to deliver message: %s: %s" % (str(msg), str(err)))
    else:
        print("Message produced: %s" % (str(msg)))

producer.produce(topic, key="herramienta", value="tuerca", callback=acked)

# Wait up to 1 second for events. Callbacks will be invoked during
# this method call if the message is acknowledged.
producer.poll(1)