
import pika
import json
import logging
from datetime import datetime

from alert_storage import save_alert


# Logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# RabbitMQ configuration
RABBITMQ_HOST = "100.114.67.33"
RABBITMQ_PORT = 5672

ALERT_QUEUE = "Alert_queue"


# Connect to RabbitMQ
def connect_rabbitmq():

    credentials = pika.PlainCredentials("guest", "guest")

    parameters = pika.ConnectionParameters(
        host=RABBITMQ_HOST,
        port=RABBITMQ_PORT,
        credentials=credentials
    )

    return pika.BlockingConnection(parameters)


# Process received alert
def process_alert(channel, method, properties, body):

    try:

        # Convert JSON message into Python dictionary
        alert = json.loads(body.decode("utf-8"))

        # Verify required fields
        required_fields = [
            "gateway_id",
            "timestamp",
            "alert_type",
            "value",
            "threshold",
            "message"
        ]

        if not isinstance(alert, dict):
            raise ValueError("Alert must be a JSON object")

        for field in required_fields:
            if field not in alert:
                raise ValueError(f"Missing field: {field}")

        # Convert timestamp into datetime
        alert["timestamp"] = datetime.fromisoformat(
            alert["timestamp"]
        )

        # Save alert in PostgreSQL
        save_alert(alert)

        # Confirm message after successful storage
        channel.basic_ack(
            delivery_tag=method.delivery_tag
        )

        logging.info(
            "Alert saved: %s from gateway %s",
            alert["alert_type"],
            alert["gateway_id"]
        )

    except (json.JSONDecodeError, UnicodeDecodeError, ValueError, KeyError) as error:

        logging.error("Invalid alert message: %s", error)

        channel.basic_nack(
            delivery_tag=method.delivery_tag,
            requeue=False
        )

    except Exception as error:

        logging.exception("Error processing alert: %s", error)

        channel.basic_nack(
            delivery_tag=method.delivery_tag,
            requeue=True
        )


# Main function
def main():

    connection = connect_rabbitmq()

    channel = connection.channel()

    # Check that the alert queue already exists
    channel.queue_declare(
        queue=ALERT_QUEUE,
        passive=True
    )

    # Process one message at a time
    channel.basic_qos(prefetch_count=1)

    # Listen to alert queue
    channel.basic_consume(
        queue=ALERT_QUEUE,
        on_message_callback=process_alert
    )

    logging.info("Alert Consumer started.")
    logging.info("Waiting for alerts...")

    try:

        channel.start_consuming()

    except KeyboardInterrupt:

        logging.info("Stopping Alert Consumer...")

        channel.stop_consuming()

    finally:

        if connection.is_open:
            connection.close()


if __name__ == "__main__":
    main()
