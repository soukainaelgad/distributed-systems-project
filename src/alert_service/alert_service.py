import os

import pika
import json
import logging

from alert_detector import detect_alerts
import grpc
from parcelles_client import get_seuils

# Logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

GATEWAY_PARCEL_MAPPING = {
    "A": "P1",
    "B": "P2",
    "C": "P3"
}

# RabbitMQ configuration
RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "100.114.67.33")
RABBITMQ_PORT = 5672

INPUT_QUEUE = "sensor_data"

ALERT_EXCHANGE = "Alert_exchange"
ALERT_QUEUE = "Alert_queue"
ALERT_ROUTING_KEY = "alert.created"


def connect_rabbitmq():

    credentials = pika.PlainCredentials("guest", "guest")

    parameters = pika.ConnectionParameters(
        host=RABBITMQ_HOST,
        port=RABBITMQ_PORT,
        credentials=credentials
    )

    connection = pika.BlockingConnection(parameters)

    return connection


def publish_alerts(channel, alerts):

    for alert in alerts:

        message = json.dumps(alert)

        channel.basic_publish(
            exchange=ALERT_EXCHANGE,
            routing_key=ALERT_ROUTING_KEY,
            body=message,
            properties=pika.BasicProperties(
                delivery_mode=2,
                content_type="application/json"
            )
        )

        logging.warning(
            "ALERT PUBLISHED: %s",
            alert["alert_type"]
        )


 

def process_message(channel, method, properties, body):

    try:

        # 1. Decode JSON message
        data = json.loads(body.decode("utf-8"))

        gateway_id = data.get("gateway_id")

        logging.info(
            "Message received from gateway: %s",
            gateway_id
        )

        # 2. Identify the parcel associated with the gateway
        parcelle_id = GATEWAY_PARCEL_MAPPING.get(gateway_id)

        if parcelle_id is None:

            logging.error(
                "Unknown gateway: %s",
                gateway_id
            )

            channel.basic_nack(
                delivery_tag=method.delivery_tag,
                requeue=False
            )

            return

        logging.info(
            "Gateway %s is associated with parcel %s",
            gateway_id,
            parcelle_id
        )

        # 3. Retrieve thresholds using gRPC
        thresholds = get_seuils(parcelle_id)

        logging.info(
            "Thresholds received for parcel %s: %s",
            parcelle_id,
            thresholds
        )

        # 4. Detect anomalies using the retrieved thresholds
        alerts = detect_alerts(data, thresholds)

        # 5. Publish alerts if detected
        if alerts:

            publish_alerts(channel, alerts)

        else:

            logging.info(
                "No anomalies detected for parcel %s.",
                parcelle_id
            )

        # 6. Acknowledge successful processing
        channel.basic_ack(
            delivery_tag=method.delivery_tag
        )

    except (json.JSONDecodeError, UnicodeDecodeError) as error:

        logging.error(
            "Invalid JSON message: %s",
            error
        )

        channel.basic_nack(
            delivery_tag=method.delivery_tag,
            requeue=False
        )

    except grpc.RpcError as error:

        logging.error(
            "gRPC request failed: %s | %s",
            error.code(),
            error.details()
        )

        # Retry the message if the Parcelles service is unavailable
        channel.basic_nack(
            delivery_tag=method.delivery_tag,
            requeue=True
        )

    except Exception as error:

        logging.exception(
            "Processing error: %s",
            error
        )

        channel.basic_nack(
            delivery_tag=method.delivery_tag,
            requeue=True
        )

def main():

    connection = connect_rabbitmq()

    channel = connection.channel()

    # Declare the alert exchange
    channel.exchange_declare(
        exchange=ALERT_EXCHANGE,
        exchange_type="direct",
        durable=True
    )

    # Declare the alert queue
  # Declare the alert queue
    channel.queue_declare(
       queue=ALERT_QUEUE,
       durable=True,
       arguments={
        "x-dead-letter-exchange": "mesures_dlx"
       }
)
    # Bind queue to exchange
    channel.queue_bind(
        exchange=ALERT_EXCHANGE,
        queue=ALERT_QUEUE,
        routing_key=ALERT_ROUTING_KEY
    )

    # Process one message at a time
    channel.basic_qos(prefetch_count=1)

    # Listen to existing sensor queue
    channel.basic_consume(
        queue=INPUT_QUEUE,
        on_message_callback=process_message
    )

    logging.info("Alert Service started.")
    logging.info("Waiting for sensor data...")

    try:

        channel.start_consuming()

    except KeyboardInterrupt:

        logging.info("Stopping Alert Service...")

        channel.stop_consuming()

    finally:

        if connection.is_open:
            connection.close()


if __name__ == "__main__":
    main()

