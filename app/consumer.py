import pika
import json

connection = pika.BlockingConnection(
    pika.ConnectionParameters("localhost")
)

channel = connection.channel()
channel.queue_declare(queue="notifications")

def callback(ch, method, properties, body):
    data = json.loads(body)

    print("\n📩 CHEGOU NA FILA!!!")
    print(f"Tipo: {data['type']}")
    print(f"Email: {data['email']}")

channel.basic_consume(
    queue="notifications",
    on_message_callback=callback,
    auto_ack=True
)

print("👷 Worker rodando... aguardando mensagens")

channel.start_consuming()