from config.kafka import create_consumer
from config.mongo import get_collection

def consume_observations():
    obs_col = get_collection("observations")
    consumer = create_consumer()

    print("Slušam Kafka poruke...")

    for message in consumer:
        obs = message.value

        doc = {
            "species_id": obs.get("species_id"),
            "location": obs.get("location"),
            "source": obs.get("source"),
            "data": obs.get("data"),        # fleksibilno!
            "timestamp": obs.get("timestamp")
        }

        obs_col.insert_one(doc)
        print("Spremljeno opažanje:", doc["species_id"])

if __name__ == "__main__":
    consume_observations()
