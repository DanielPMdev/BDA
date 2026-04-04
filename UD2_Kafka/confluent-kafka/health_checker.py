from confluent_kafka.admin import AdminClient
import time

def cluster_health_check():
    print("🩺 VERIFICACIÓN DE SALUD DEL CLÚSTER")
    print("=" * 45)
    
    admin = AdminClient({
        'bootstrap.servers': '192.168.208.105:9092,192.168.208.112:9092,192.168.208.111:9092, 192.168.208.118:9092'
    })
    
    try:
        metadata = admin.list_topics(timeout=5)
        
        print(f"✅ Cluster accesible - ID: {metadata.cluster_id}")
        print(f"👥 Brokers conectados: {len(metadata.brokers)}")
        
        # Verificar topics críticos
        critical_topics = ['test-equipo', 'miguelTopic', 'Daniel', 'Ctopic', 'alejandro_topic']
        
        for topic in critical_topics:
            if topic in metadata.topics:
                topic_info = metadata.topics[topic]
                partitions_ok = 0
                
                for partition_id, partition in topic_info.partitions.items():
                    if partition.leader != -1 and len(partition.isrs) >= 1:
                        partitions_ok += 1
                
                status = "✅" if partitions_ok == len(topic_info.partitions) else "⚠️"
                print(f"{status} {topic}: {partitions_ok}/{len(topic_info.partitions)} particiones OK")
        
        return True
        
    except Exception as e:
        print(f"🔴 Cluster no accesible: {e}")
        return False

# Monitoreo continuo
if __name__ == "__main__":
    print("Iniciando monitor de salud (Ctrl+C para parar)...")
    
    try:
        while True:
            print(f"\n[{time.strftime('%H:%M:%S')}]")
            cluster_health_check()
            time.sleep(10)  # Verificar cada 10 segundos
    except KeyboardInterrupt:
        print("\n🛑 Monitor detenido")
