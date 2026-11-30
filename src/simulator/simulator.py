
import random
import time
import json
from datetime import datetime
from anomalies import apply_anomaly
from publisher import connect_rabbitmq, publish_message, close_connection

# Configuration des passerelles
GATEWAYS = ["A", "B", "C"]

# Génération des données d'une passerelle
def generate_sensor_data(gateway_id):

    data = {
        "gateway_id": gateway_id,
        "timestamp": datetime.now().isoformat(),
        "sensors": {
            "soil_humidity": round(random.uniform(20, 80), 2),
            "temperature": round(random.uniform(15, 40), 2),
            "air_humidity": round(random.uniform(30, 90), 2)
        }
    }

    return data


# Simulation continue
def run_simulator():

    print("Agricultural IoT Sensor Simulator Started")

    connection, channel = connect_rabbitmq()

    if connection is None:
        print("Cannot connect to RabbitMQ.")
        return

    try:
        while True:

            for gateway in GATEWAYS:

                sensor_data = generate_sensor_data(gateway)

                print("\nNew sensor data:")
                print(json.dumps(sensor_data, indent=4))

                publish_message(channel, sensor_data)

            time.sleep(3)

    except KeyboardInterrupt:
        print("\nSimulator stopped.")

    finally:
        close_connection(connection)

if __name__ == "__main__":
    run_simulator()

