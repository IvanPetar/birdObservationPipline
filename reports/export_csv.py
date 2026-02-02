import csv
from typing import Dict, Any, Optional
from config.mongo import get_collection

OUT_CSV = "reports/audio_classification_report.csv"

def top_prediction(result: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    # očekujemo strukturu: result.results = [ { scientific_name, common_name, confidence, ... }, ... ]
    results = result.get("results")
    if not isinstance(results, list) or not results:
        return None
    return max(results, key=lambda r: r.get("confidence", 0))

def export_csv():
    col = get_collection("audio_classification")

    with open(OUT_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "audio_id",
            "filename",
            "status",
            "top_scientific_name",
            "top_common_name",
            "top_confidence",
            "api_url"
        ])

        for doc in col.find():
            status = doc.get("status")
            filename = doc.get("filename")
            audio_id = doc.get("audio_id")
            api_url = doc.get("api_url")

            sci = com = conf = None
            if status == "ok":
                top = top_prediction(doc.get("result", {}))
                if top:
                    sci = top.get("scientific_name")
                    com = top.get("common_name")
                    conf = top.get("confidence")

            writer.writerow([
                audio_id,
                filename,
                status,
                sci,
                com,
                conf,
                api_url
            ])

    print(f"CSV napravljen: {OUT_CSV}")

if __name__ == "__main__":
    export_csv()
