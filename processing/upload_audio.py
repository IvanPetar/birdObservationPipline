import os
import uuid
from config.minio import client, init_bucket, BUCKET_NAME
from config.mongo import get_collection

AUDIO_DIR = "audio"

def upload_audio():
    init_bucket()
    audio_col = get_collection("audio_files")

    for filename in os.listdir(AUDIO_DIR):
        file_path = os.path.join(AUDIO_DIR, filename)

        if not os.path.isfile(file_path):
            continue

        audio_id = str(uuid.uuid4())
        object_name = f"{audio_id}_{filename}"

        with open(file_path, "rb") as file_data:
            client.put_object(
                BUCKET_NAME,
                object_name,
                file_data,
                length=os.path.getsize(file_path)
            )

        doc = {
            "audio_id": audio_id,
            "filename": filename,
            "minio_object": object_name
        }

        audio_col.insert_one(doc)
        print("Uploadan audio:", filename)

if __name__ == "__main__":
    upload_audio()
