from kafka import KafkaProducer
import json

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

message = {
    "species_id": "Parus major",
    "location": {"lat": 45.81, "lon": 15.98},
    "source": "ornitho",
    "data": {
        "wingspan_cm": 22,
        "migration_status": "resident"
    },
    "timestamp": "2026-02-01T12:30:00"
}

producer.send("bird-observations", message)
producer.flush()

print("Poruka poslana")