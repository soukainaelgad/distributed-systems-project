
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import redis
import json
import psycopg2
import os

app = FastAPI(title="IoT Monitoring API")

# Autoriser le dashboard à accéder à l'API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# Connexion Redis
redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis-iot"),
    port=int(os.getenv("REDIS_PORT", 6379)),
    decode_responses=True
)

# Connexion PostgreSQL
def get_postgres_connection():
    return psycopg2.connect(
        host=os.getenv("POSTGRES_HOST", "postgres-iot"),
        port=int(os.getenv("POSTGRES_PORT", 5432)),
        database=os.getenv("POSTGRES_DB", "iot_db"),
        user=os.getenv("POSTGRES_USER", "iot_user"),
        password=os.getenv("POSTGRES_PASSWORD", "iot_password")
    )


# 1. Dernière mesure depuis Redis
@app.get("/api/gateways/{gateway_id}/latest")
def get_latest_measurement(gateway_id: str):

    key = f"latest_measurement:{gateway_id}"
    data = redis_client.get(key)

    if data is None:
        raise HTTPException(
            status_code=404,
            detail="No measurement found"
        )

    return json.loads(data)


# 2. Historique depuis PostgreSQL
@app.get("/api/gateways/{gateway_id}/history")
def get_measurement_history(
    gateway_id: str,
    limit: int = 100
):

    if limit < 1 or limit > 1000:
        raise HTTPException(
            status_code=400,
            detail="Limit must be between 1 and 1000"
        )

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
            ORDER BY measured_at DESC
            LIMIT %s
        """

        cursor.execute(query, (gateway_id, limit))
        rows = cursor.fetchall()

        result = []

        for row in rows:
            result.append({
                "gateway_id": row[0],
                "timestamp": row[1].isoformat(),
                "soil_humidity": row[2],
                "temperature": row[3],
                "air_humidity": row[4]
            })

        return {
            "gateway_id": gateway_id,
            "count": len(result),
            "measurements": result
        }

    finally:
        cursor.close()
        connection.close()


# 3. Consulter les alertes depuis PostgreSQL
@app.get("/api/alerts")
def get_alerts(limit: int = 100):

    if limit < 1 or limit > 1000:
        raise HTTPException(
            status_code=400,
            detail="Limit must be between 1 and 1000"
        )

    connection = get_postgres_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM alerts
            ORDER BY id DESC
            LIMIT %s
        """, (limit,))

        rows = cursor.fetchall()

        columns = [desc[0] for desc in cursor.description]

        result = [
            dict(zip(columns, row))
            for row in rows
        ]

        return {
            "count": len(result),
            "alerts": result
        }

    finally:
        cursor.close()
        connection.close()
