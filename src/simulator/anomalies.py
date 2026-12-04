
import random

def generate_anomaly():
    """
    Retourne True si une anomalie
    doit être simulée (10 % de probabilité).
    """
    return random.random() < 0.10


def apply_anomaly(sensor_data):
    """
    Modifie une mesure pour simuler une anomalie.
    """
    if generate_anomaly():

        sensor = random.choice([
            "soil_humidity",
            "temperature",
            "air_humidity"
        ])

        if sensor == "soil_humidity":
            sensor_data["sensors"][sensor] = 5.0

        elif sensor == "temperature":
            sensor_data["sensors"][sensor] = 65.0

        elif sensor == "air_humidity":
            sensor_data["sensors"][sensor] = 110.0

        print(f"ANOMALY generated: {sensor}")

    return sensor_data
