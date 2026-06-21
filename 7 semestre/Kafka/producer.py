import json, time, random
from kafka import KafkaProducer
from datetime import datetime

# Conectar al broker Kafka
producer = KafkaProducer(
    bootstrap_servers=['localhost:9092'],
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

SENSORES = ['sensor-01', 'sensor-02', 'sensor-03']
TOPIC = 'eventos-sensores'

while True:
    evento = {
        'sensor_id': random.choice(SENSORES),
        'temperatura': round(random.uniform(18.0, 45.0), 2),
        'humedad': round(random.uniform(30.0, 90.0), 2),
        'timestamp': datetime.now().isoformat()
    }

    producer.send(TOPIC, value=evento)
    print(f"✉ Enviado al topic {TOPIC}: {evento}")
    time.sleep(1)  # un evento por segundo
