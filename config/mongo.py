from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "bird_pipeline"

client = MongoClient(MONGO_URI)
db = client[DB_NAME]

def get_collection(name: str):
    return db[name]
