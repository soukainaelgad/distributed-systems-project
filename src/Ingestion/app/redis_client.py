
import redis
import json
import os

# Redis connection
redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis-iot"),
    port=int(os.getenv("REDIS_PORT", 6379)),
    decode_responses=True
)

# Save the latest measurement for each gateway
def save_latest_measurement(message):

    gateway_id = message["gateway_id"]

    key = f"latest_measurement:{gateway_id}"

    redis_client.set(
        key,
        json.dumps(message)
    )

    print(f"Measurement cached in Redis for Gateway {gateway_id}")
