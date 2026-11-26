
from postgresql import get_postgres_connection


def save_alert(alert):

    connection = get_postgres_connection()

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO alerts (
                gateway_id,
                alert_type,
                value,
                threshold,
                message,
                created_at
            )
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (
            alert["gateway_id"],
            alert["alert_type"],
            alert["value"],
            alert["threshold"],
            alert["message"],
            alert["timestamp"]
        )

        cursor.execute(query, values)

        connection.commit()

        print("Alert saved in PostgreSQL successfully!")

        cursor.close()

    except Exception as e:
        connection.rollback()
        print("PostgreSQL alert insertion error:", e)
        raise

    finally:
        connection.close()
