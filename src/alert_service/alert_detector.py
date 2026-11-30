
def detect_alerts(data, thresholds):

    alerts = []

    gateway_id = data.get("gateway_id", "unknown")
    timestamp = data.get("timestamp")
    parcelle_id = thresholds.get("parcelle_id", "unknown")

    sensors = data.get("sensors", {})

    soil_humidity = sensors.get("soil_humidity")
    temperature = sensors.get("temperature")
    air_humidity = sensors.get("air_humidity")

    # Rule 1: Low soil humidity
    if soil_humidity is not None and soil_humidity < thresholds["humidite_sol_min"]:
        alerts.append({
            "gateway_id": gateway_id,
            "parcelle_id": parcelle_id,
            "timestamp": timestamp,
            "alert_type": "LOW_SOIL_HUMIDITY",
            "sensor": "soil_humidity",
            "value": soil_humidity,
            "threshold": thresholds["humidite_sol_min"],
            "severity": "WARNING",
            "message": "Low soil humidity detected"
        })

    # Rule 2: High soil humidity
    if soil_humidity is not None and soil_humidity > thresholds["humidite_sol_max"]:
        alerts.append({
            "gateway_id": gateway_id,
            "parcelle_id": parcelle_id,
            "timestamp": timestamp,
            "alert_type": "HIGH_SOIL_HUMIDITY",
            "sensor": "soil_humidity",
            "value": soil_humidity,
            "threshold": thresholds["humidite_sol_max"],
            "severity": "WARNING",
            "message": "High soil humidity detected"
        })

    # Rule 3: Low temperature
    if temperature is not None and temperature < thresholds["temperature_min"]:
        alerts.append({
            "gateway_id": gateway_id,
            "parcelle_id": parcelle_id,
            "timestamp": timestamp,
            "alert_type": "LOW_TEMPERATURE",
            "sensor": "temperature",
            "value": temperature,
            "threshold": thresholds["temperature_min"],
            "severity": "WARNING",
            "message": "Low temperature detected"
        })

    # Rule 4: High temperature
    if temperature is not None and temperature > thresholds["temperature_max"]:
        alerts.append({
            "gateway_id": gateway_id,
            "parcelle_id": parcelle_id,
            "timestamp": timestamp,
            "alert_type": "HIGH_TEMPERATURE",
            "sensor": "temperature",
            "value": temperature,
            "threshold": thresholds["temperature_max"],
            "severity": "CRITICAL",
            "message": "High temperature detected"
        })

    # Rule 5: Low air humidity
    if air_humidity is not None and air_humidity < thresholds["humidite_air_min"]:
        alerts.append({
            "gateway_id": gateway_id,
            "parcelle_id": parcelle_id,
            "timestamp": timestamp,
            "alert_type": "LOW_AIR_HUMIDITY",
            "sensor": "air_humidity",
            "value": air_humidity,
            "threshold": thresholds["humidite_air_min"],
            "severity": "WARNING",
            "message": "Low air humidity detected"
        })

    # Rule 6: High air humidity
    if air_humidity is not None and air_humidity > thresholds["humidite_air_max"]:
        alerts.append({
            "gateway_id": gateway_id,
            "parcelle_id": parcelle_id,
            "timestamp": timestamp,
            "alert_type": "HIGH_AIR_HUMIDITY",
            "sensor": "air_humidity",
            "value": air_humidity,
            "threshold": thresholds["humidite_air_max"],
            "severity": "WARNING",
            "message": "High air humidity detected"
        })

    return alerts
