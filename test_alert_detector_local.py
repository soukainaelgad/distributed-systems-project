
from src.alert_service.alert_detector import detect_alerts

thresholds = {
    "parcelle_id": "P1",
    "humidite_sol_min": 30,
    "humidite_sol_max": 80,
    "temperature_min": 5,
    "temperature_max": 35,
    "humidite_air_min": 20,
    "humidite_air_max": 90
}

# Test 1: Normal measurements
normal_data = {
    "gateway_id": "A",
    "timestamp": "2026-11-26T20:00:00",
    "sensors": {
        "soil_humidity": 50,
        "temperature": 25,
        "air_humidity": 60
    }
}

# Test 2: Abnormal measurements
abnormal_data = {
    "gateway_id": "A",
    "timestamp": "2026-11-26T20:05:00",
    "sensors": {
        "soil_humidity": 20,
        "temperature": 40,
        "air_humidity": 95
    }
}

print("=== NORMAL TEST ===")
print(detect_alerts(normal_data, thresholds))

print("\n=== ABNORMAL TEST ===")
alerts = detect_alerts(abnormal_data, thresholds)

for alert in alerts:
    print(alert)
