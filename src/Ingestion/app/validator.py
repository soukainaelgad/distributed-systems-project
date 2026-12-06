
import json
import math
from datetime import datetime

# Allowed parcel/gateway IDs
ALLOWED_GATEWAYS = {"P1", "P2", "P3"}


def validate_message(body):

    # 1. Check JSON format
    try:
        message = json.loads(body.decode("utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError):
        raise ValueError("Invalid JSON format")

    # 2. Check message structure
    if not isinstance(message, dict):
        raise ValueError("Message must be a JSON object")

    required_fields = ["gateway_id", "timestamp", "sensors"]

    for field in required_fields:
        if field not in message:
            raise ValueError(f"Missing field: {field}")

    # 3. Check gateway_id
    gateway_id = message["gateway_id"]

    if not isinstance(gateway_id, str):
        raise ValueError("Invalid gateway_id")

    if gateway_id not in ALLOWED_GATEWAYS:
        raise ValueError(
            "Invalid gateway_id. Allowed IDs: P1, P2, P3"
        )

    # 4. Check timestamp
    if not isinstance(message["timestamp"], str):
        raise ValueError("Invalid timestamp")

    try:
        datetime.fromisoformat(
            message["timestamp"].replace("Z", "+00:00")
        )
    except ValueError:
        raise ValueError("Invalid timestamp format")

    # 5. Check sensors structure
    sensors = message["sensors"]

    if not isinstance(sensors, dict):
        raise ValueError("Sensors must be an object")

    required_sensors = [
        "soil_humidity",
        "temperature",
        "air_humidity"
    ]

    for sensor in required_sensors:

        if sensor not in sensors:
            raise ValueError(f"Missing sensor: {sensor}")

        value = sensors[sensor]

        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"Invalid value for {sensor}")

        if not math.isfinite(value):
            raise ValueError(f"Non-finite value for {sensor}")

    # 6. Check sensor ranges
    if not 0 <= sensors["soil_humidity"] <= 100:
        raise ValueError("Soil humidity must be between 0 and 100")

    if not 0 <= sensors["air_humidity"] <= 100:
        raise ValueError("Air humidity must be between 0 and 100")

    if not -40 <= sensors["temperature"] <= 85:
        raise ValueError("Temperature is outside the accepted range")

    return message
