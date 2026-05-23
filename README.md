# Notification System

Sistema de notificações assíncronas usando fila de mensagens.

## 🚀 Tecnologias
- FastAPI
- RabbitMQ
- Python
- Docker

## 📌 Como funciona

1. API recebe pedido
2. Envia mensagem para fila
3. Worker consome mensagem
4. Processa notificação

## ▶️ Como rodar

### 1. Subir RabbitMQ
docker-compose -f docker/rabbitmq.yml up -d

### 2. Instalar dependências
pip install -r requirements.txt

### 3. Rodar API
uvicorn app.main:app --reload

### 4. Rodar worker
python app/consumer.py