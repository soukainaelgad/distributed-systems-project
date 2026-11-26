
from fastapi import FastAPI, HTTPException
import json

from redis_client import redis_client
from postgresql import get_postgres_connection

app = FastAPI(title="IoT Ingestion API")


# 1. Get latest measurement from Redis
@app.get("/api/gateways/{gateway_id}/latest")
def get_latest_measurement(gateway_id: str):

    key = f"latest_measurement:{gateway_id}"

    data = redis_client.get(key)

    if data is None:
        raise HTTPException(
            status_code=404,
            detail="No measurement found for this gateway"
        )

    return json.loads(data)


# 2. Get measurement history from PostgreSQL
@app.get("/api/gateways/{gateway_id}/history")
def get_measurement_history(gateway_id: str):

    connection = get_postgres_connection()

    try:
        cursor = connection.cursor()

        query = """
            SELECT
                gateway_id,
                measured_at,
                soil_humidity,
                temperature,
                air_humidity
            FROM measurements
            WHERE gateway_id = %s
            ORDER BY measured_at ASC
        """

        cursor.execute(query, (gateway_id,))

        rows = cursor.fetchall()

        measurements = []

        for row in rows:
            measurements.append({
                "gateway_id": row[0],
                "timestamp": row[1].isoformat(),
                "soil_humidity": row[2],
                "temperature": row[3],
                "air_humidity": row[4]
            })

        cursor.close()

        return {
            "gateway_id": gateway_id,
            "measurements": measurements
        }

    finally:
        connection.close()
