import os
import requests
from config.mongo import get_collection

AUDIO_DIR = "audio"
API_URL = "https://aves.regoch.net/api/classify"

def classify_audio():
    audio_col = get_collection("audio_files")
    result_col = get_collection("audio_classification")

    print("Pokrećem klasifikaciju putem API-ja...")

    for audio in audio_col.find():
        filename = audio["filename"]
        path = os.path.join(AUDIO_DIR, filename)

        if not os.path.exists(path):
            print("Fajl ne postoji:", filename)
            continue

        try:
            with open(path, "rb") as f:
                files = {"file": (filename, f, "application/octet-stream")}
                response = requests.post(API_URL, files=files, timeout=60)

            response.raise_for_status()
            result = response.json()

            doc = {
                "audio_id": audio["audio_id"],
                "filename": filename,
                "api_url": API_URL,
                "result": result,
                "status": "ok"
            }

            result_col.insert_one(doc)
            print("Klasificirano:", filename)

        except Exception as e:
            result_col.insert_one({
                "audio_id": audio["audio_id"],
                "filename": filename,
                "api_url": API_URL,
                "status": "error",
                "error": str(e)
            })
            print("Greška:", filename, e)

if __name__ == "__main__":
    classify_audio()
