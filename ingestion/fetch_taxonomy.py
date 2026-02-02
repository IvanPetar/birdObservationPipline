import requests
from config.mongo import get_collection

API_URL = "https://aves.regoch.net/aves.json"

def fetch_taxonomy():
    species_col = get_collection("species")

    print("Dohvaćam taksonomiju ptica (JSON)...")
    response = requests.get(API_URL, timeout=30)
    response.raise_for_status()

    species_list = response.json()

    print(f"Broj vrsta dohvaćenih: {len(species_list)}")

    for species in species_list:
        doc = {
            "scientific_name": species.get("scientificName"),
            "canonical_name": species.get("canonicalName"),
            "rank": species.get("rank"),
            "family": species.get("family"),
            "order": species.get("order")
        }

        species_col.update_one(
            {"scientific_name": doc["scientific_name"]},
            {"$set": doc},
            upsert=True
        )

    print("Taksonomija uspješno spremljena u MongoDB.")

if __name__ == "__main__":
    fetch_taxonomy()
