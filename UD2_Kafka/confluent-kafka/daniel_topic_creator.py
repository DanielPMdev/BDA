from confluent_kafka.admin import AdminClient, NewTopic

# Configuración del cliente (usa la IP de tu comando shell si no es localhost)
conf = {'bootstrap.servers': '192.168.208.105:9092,192.168.208.112:9092,192.168.208.111:9092'} 
admin_client = AdminClient(conf)

# Definición de variables
nombre_topic = "Daniel"
num_particiones = 3
factor_replicacion = 3  

# Creamos el objeto NewTopic
topico = NewTopic(nombre_topic, num_particiones, factor_replicacion)

# Enviamos la solicitud de creación
resultado = admin_client.create_topics(new_topics=[topico])

# Procesamos los resultados (esperamos a los futuros)
for topic, future in resultado.items():
    try:
        future.result()  # Bloquea hasta que la operación finalice o falle
        print(f"Se ha creado el topic '{topic}'")
        print(f"   - Particiones: {num_particiones}")
        print(f"   - Factor de Replicación: {factor_replicacion}")

    except Exception as e:
        print(f"Error al crear el topic '{topic}'.")
        print(f"   Detalle: {e}")