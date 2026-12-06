
import os
import psycopg2


# PostgreSQL connection
def get_postgres_connection():

    connection = psycopg2.connect(
        host=os.getenv("POSTGRES_HOST", "localhost"),
        port=int(os.getenv("POSTGRES_PORT", "5432")),
        database=os.getenv("POSTGRES_DB", "iot_db"),
        user=os.getenv("POSTGRES_USER", "iot_user"),
        password=os.getenv("POSTGRES_PASSWORD", "iot_password")
    )

    return connection


# Save measurement in PostgreSQL
def save_measurement_postgres(message, mongo_id=None):

    connection = get_postgres_connection()

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO measurements (
                gateway_id,
                measured_at,
                soil_humidity,
                temperature,
                air_humidity,
                mongo_id
            )
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        sensors = message["sensors"]

        values = (
            message["gateway_id"],
            message["timestamp"],
            sensors["soil_humidity"],
            sensors["temperature"],
            sensors["air_humidity"],
            str(mongo_id) if mongo_id else None
        )

        cursor.execute(query, values)

        connection.commit()

        print("Measurement saved in PostgreSQL successfully!")

        cursor.close()

    except Exception as e:

        connection.rollback()

        print("PostgreSQL insertion error:", e)

        raise

    finally:
        connection.close()
