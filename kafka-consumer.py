from kafka import KafkaConsumer
import json
import time

topic_name = 'meu_topico_de_teste'


 #Configura o consumidor
consumer = KafkaConsumer(
    topic_name,
    bootstrap_servers='localhost:9092',
    auto_offset_reset='earliest',
    enable_auto_commit=True,
    group_id='meu_grupo_de_consumidores',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

try:
    for message in consumer:
        print(f"Mensagem recebida: Tópico={message.topic}, Partição={message.partition}, Offset={message.offset}")
        print(f"Valor: {message.value}")
        # Se você quiser parar após a primeira mensagem
        break

except Exception as e:
    print(f"Erro ao consumir mensagem: {e}")

finally:
    consumer.close()
