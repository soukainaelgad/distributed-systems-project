
import os
from pymongo import MongoClient

# 1. MongoDB connection
MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017/")

client = MongoClient(
    MONGO_URL,
    serverSelectionTimeoutMS=5000
)

# 2. Check MongoDB connection
client.admin.command("ping")

print("Connected to MongoDB successfully!")

# 3. Select database
db = client["iot_database"]

# 4. Select collection
measurements_collection = db["mesures"]


# 5. Save measurement
def save_measurement(message):

    result = measurements_collection.insert_one(message)

    print("Measurement saved successfully!")
    print("MongoDB ID:", result.inserted_id)

    return result.inserted_id
