from fastapi import FastAPI
import pika
import json

app = FastAPI()

@app.get("/")
def home():
    return {"status": "API funcionando"}

@app.post("/order")
def create_order():

    print("ENVIANDO MENSAGEM PARA FILA")

    connection = pika.BlockingConnection(
        pika.ConnectionParameters("localhost")
    )

    channel = connection.channel()
    channel.queue_declare(queue="notifications")

    message = {
        "type": "ORDER_APPROVED",
        "email": "cliente@email.com"
    }

    channel.basic_publish(
        exchange='',
        routing_key='notifications',
        body=json.dumps(message)
    )

    connection.close()

    return {"message": "Pedido enviado para fila"}