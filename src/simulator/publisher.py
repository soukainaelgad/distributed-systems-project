import os

import pika
import json

# RabbitMQ configuration
RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "100.114.67.33")
RABBITMQ_PORT = 5672

QUEUE_NAME = "sensor_data"


def connect_rabbitmq():
    """Establish connection with RabbitMQ."""

    try:
        connection = pika.BlockingConnection(
            pika.ConnectionParameters(
                host=RABBITMQ_HOST,
                port=RABBITMQ_PORT,
                credentials=pika.PlainCredentials("guest", "guest")
            )
        )

        channel = connection.channel()

        # Declare the sensor queue
        channel.queue_declare(
            queue=QUEUE_NAME,
            durable=True,
            arguments={
                "x-dead-letter-exchange": "mesures_dlx",
                "x-dead-letter-routing-key": "dead"
            }
        )

        print("Connected to RabbitMQ successfully!")

        return connection, channel

    except pika.exceptions.AMQPConnectionError as error:
        print(f"RabbitMQ connection error: {error}")
        return None, None


def publish_message(channel, sensor_data):
    """Publish sensor data to RabbitMQ."""

    try:
        message = json.dumps(sensor_data)

        channel.basic_publish(
            exchange="",
            routing_key=QUEUE_NAME,
            body=message,
            properties=pika.BasicProperties(
                content_type="application/json",
                delivery_mode=2
            )
        )

        print(f"Message sent to queue '{QUEUE_NAME}'")

    except pika.exceptions.AMQPError as error:
        print(f"Publishing error: {error}")


def close_connection(connection):
    """Close RabbitMQ connection."""

    if connection and connection.is_open:
        connection.close()
        print("RabbitMQ connection closed.")

