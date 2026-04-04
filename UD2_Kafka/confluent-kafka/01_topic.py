from confluent_kafka.admin import AdminClient, NewTopic


admin_client = AdminClient({'bootstrap.servers':'localhost:9092'})

nombre = "nuevo-topic"

particiones = 3

topico = NewTopic(nombre, particiones)

resultado = admin_client.create_topics(new_topics=[topico])


for topic, future in resultado.items():
    try:
        future.result()
        print(f"Se crean el topic {topic} con Nº Particiones {particiones} \n")

    except Exception as e:
        print(f"Error al crear el topic {topic}. Error: {e}")