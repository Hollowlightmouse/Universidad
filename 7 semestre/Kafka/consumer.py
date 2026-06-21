import json
from kafka import KafkaConsumer

# Suscribirse al topic
TOPIC = 'eventos-sensores'
consumer = KafkaConsumer(
    TOPIC,
    bootstrap_servers=['localhost:9092'],
    auto_offset_reset='earliest',  # desde el inicio
    group_id='grupo-monitoreo-2',
    value_deserializer=lambda m:
        json.loads(m.decode('utf-8'))
)

print(f"👂 Escuchando eventos en {TOPIC}...")

for mensaje in consumer:
    dato = mensaje.value
    temp = dato['temperatura']

    # Alerta si temperatura > 40°C
    alerta = "🔴 ALERTA" if temp > 40 else "🟢 OK"

    print(f"[{alerta}] {dato['sensor_id']}: "
          f"{temp}°C | offset={mensaje.offset}")