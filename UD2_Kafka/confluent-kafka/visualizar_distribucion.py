from confluent_kafka.admin import AdminClient

def analyze_topic_distribution(topic_name):
    admin = AdminClient({
        'bootstrap.servers': '192.168.208.105:9092,192.168.208.112:9092,192.168.208.111:9092'
    })
    
    metadata = admin.list_topics(timeout=10)
    topic = metadata.topics.get(topic_name)
    
    if not topic:
        print(f"❌ Topic '{topic_name}' no encontrado")
        return
    
    print(f"\n📊 ANÁLISIS DE DISTRIBUCIÓN: {topic_name}")
    print("=" * 50)
    
    broker_distribution = {1: 0, 2: 0, 3: 0}
    
    for partition_id, partition in topic.partitions.items():
        print(f"\nPartition {partition_id}:")
        print(f"  Líder: Broker {partition.leader}")
        print(f"  Réplicas: {partition.replicas}")
        print(f"  ISR: {partition.isrs}")
        
        # Contar distribución
        for broker in partition.replicas:
            broker_distribution[broker] = broker_distribution.get(broker, 0) + 1
    
    print(f"\n📈 DISTRIBUCIÓN POR BROKER:")
    for broker_id, count in broker_distribution.items():
        print(f"  Broker {broker_id}: {count} réplicas")
    
    # Análisis de balance
    avg = sum(broker_distribution.values()) / len(broker_distribution)
    print(f"\n⚖️  Balance: {'✅ BUENO' if max(broker_distribution.values()) - avg < 2 else '⚠️ DESBALANCEADO'}")

# Ejecutar para tu topic
if __name__ == "__main__":
    topic = input("Nombre del topic a analizar: ")
    analyze_topic_distribution(topic)
