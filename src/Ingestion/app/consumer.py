
import pika
import json
import os

from validator import validate_message
from database import save_measurement
from redis_client import redis_client
from postgresql import save_measurement_postgres

# RabbitMQ configuration
RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "localhost")
RABBITMQ_PORT = 5672
RABBITMQ_USER = "guest"
RABBITMQ_PASSWORD = "guest"

QUEUE_NAME = "sensor_data"

# Allowed parcel IDs
ALLOWED_GATEWAYS = ["P1", "P2", "P3"]


# Process received message
def process_message(channel, method, properties, body):

    print("\n========== NEW SENSOR DATA ==========")

    try:

        # 1. Validate message
        message = validate_message(body)

        gateway_id = message["gateway_id"]

        # 2. Check gateway ID
        if gateway_id not in ALLOWED_GATEWAYS:
            raise ValueError(
                f"Invalid gateway ID: {gateway_id}. "
                f"Allowed IDs: {ALLOWED_GATEWAYS}"
            )

        print("Message validated successfully!")
        print("Gateway ID:", gateway_id)
        print("Timestamp:", message["timestamp"])
        print("Sensors:", message["sensors"])

        # 3. Store measurement in MongoDB
        mongo_id = save_measurement(message)

        print("Measurement saved in MongoDB successfully!")
        print("MongoDB ID:", mongo_id)

        # 4. Store measurement in PostgreSQL
        save_measurement_postgres(message, mongo_id)

        print("Measurement saved in PostgreSQL successfully!")

        # 5. Store latest measurement in Redis
        redis_client.set(
            f"latest_measurement:{gateway_id}",
            json.dumps(message, default=str)
        )

        print("Measurement saved in Redis successfully!")

        # 6. ACK after successful storage
        channel.basic_ack(
            delivery_tag=method.delivery_tag
        )

        print("Message acknowledged (ACK)")

    except ValueError as e:

        print("Validation error:", e)

        channel.basic_nack(
            delivery_tag=method.delivery_tag,
            requeue=False
        )

        print("Message rejected (NACK)")

    except Exception as e:

        print("Processing or database error:", e)

        channel.basic_nack(
            delivery_tag=method.delivery_tag,
            requeue=True
        )

        print("Message returned to queue (NACK)")


# Start consumer
def start_consumer():

    credentials = pika.PlainCredentials(
        RABBITMQ_USER,
        RABBITMQ_PASSWORD
    )

    connection = pika.BlockingConnection(
        pika.ConnectionParameters(
            host=RABBITMQ_HOST,
            port=RABBITMQ_PORT,
            credentials=credentials
        )
    )

    channel = connection.channel()

    channel.basic_qos(prefetch_count=1)

    print("Connected to RabbitMQ")
    print(f"Listening to queue: {QUEUE_NAME}")
    print("Waiting for sensor measurements...")

    channel.basic_consume(
        queue=QUEUE_NAME,
        on_message_callback=process_message,
        auto_ack=False
    )

    try:
        channel.start_consuming()

    except KeyboardInterrupt:
        print("\nConsumer stopped by user.")

    finally:

        if connection.is_open:
            connection.close()

        print("RabbitMQ connection closed.")


if __name__ == "__main__":
    start_consumer()
