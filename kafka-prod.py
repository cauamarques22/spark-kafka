from kafka import KafkaProducer, KafkaConsumer
import json
import time

# Configura o produtor
producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

# Nome do tópico
topic_name = 'meu_topico_de_teste'


for i in range(10):        
    # Mensagem a ser enviada
    message = {'conteudo': f'Esta é uma mensagem de teste {i}!', 'timestamp': time.time()}

    print(f"Enviando mensagem para o tópico '{topic_name}'...")
    future = producer.send(topic_name, value=message)
    record_metadata = future.get(timeout=10)
    print(f"Mensagem enviada com sucesso para o tópico: {record_metadata.topic}, partição: {record_metadata.partition}, offset: {record_metadata.offset}")

producer.close()
