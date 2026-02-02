# Bird Observation Pipeline – Snakemake
import os

# CONFIG
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
MONGO_DB = os.getenv("MONGO_DB", "bird_pipeline")

LOGS_DIR = "logs"
REPORTS_DIR = "reports"

# PowerShell helper (Windows-safe)
def ps(cmd: str) -> str:
    return (
        "powershell -NoProfile -Command "
        "\"New-Item -ItemType Directory -Force -Path {logs},{reports} | Out-Null; {cmd}\""
    ).format(
        logs=LOGS_DIR,
        reports=REPORTS_DIR,
        cmd=cmd.replace('"', '\\"')
    )

# ----------------------------
# PIPELINE
# ----------------------------
rule all:
    input:
        f"{REPORTS_DIR}/audio_classification_report.csv"


rule fetch_taxonomy:
    output:
        f"{LOGS_DIR}/fetch_taxonomy.done"
    shell:
        ps(
            "python -m ingestion.fetch_taxonomy; "
            "Set-Content -Path logs/fetch_taxonomy.done -Value ok"
        )


rule upload_audio:
    input:
        f"{LOGS_DIR}/fetch_taxonomy.done"
    output:
        f"{LOGS_DIR}/upload_audio.done"
    shell:
        ps(
            "python -m processing.upload_audio; "
            "Set-Content -Path logs/upload_audio.done -Value ok"
        )


rule classify_audio:
    input:
        f"{LOGS_DIR}/upload_audio.done"
    output:
        f"{LOGS_DIR}/classify_audio.done"
    shell:
        ps(
            "python -m processing.classify_audio; "
            "Set-Content -Path logs/classify_audio.done -Value ok"
        )


rule export_csv:
    input:
        f"{LOGS_DIR}/classify_audio.done"
    output:
        f"{REPORTS_DIR}/audio_classification_report.csv"
    shell:
        ps(
            "python -m reports.export_csv"
        )
