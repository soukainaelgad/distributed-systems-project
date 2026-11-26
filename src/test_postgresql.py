
from postgresql import save_measurement_postgres

# Simulated IoT measurement
message = {
    "gateway_id": "TEST",
    "timestamp": "2026-11-21T01:45:00",
    "sensors": {
        "soil_humidity": 24.98,
        "temperature": 28.22,
        "air_humidity": 40.24
    }
}

save_measurement_postgres(message)

print("PostgreSQL insertion test completed!")
