# Bird Observation Pipeline

This project implements a data processing pipeline for bird observations and bird song audio classification.  
The pipeline integrates multiple services and processes real data using a reproducible and automated workflow orchestrated with Snakemake.

The project was developed as part of the **PPPK** course.

---

## Project Overview

The pipeline performs the following steps:

1. **Fetch bird taxonomy**
   - Retrieves real bird taxonomy data from an external API
   - Stores taxonomy data in MongoDB

2. **Upload audio recordings**
   - Locally stored bird audio recordings are uploaded to object storage (MinIO)

3. **Classify bird sounds**
   - Audio files are sent to an external machine learning API for bird sound classification
   - Classification results and errors are stored in MongoDB

4. **Generate CSV report**
   - Classification results are exported to a CSV report

5. **Pipeline orchestration**
   - All steps are orchestrated and executed using Snakemake

---

## Technologies Used

- Python 3
- Docker and Docker Compose
- MongoDB
- MinIO (S3-compatible object storage)
- Kafka
- Snakemake
- External REST API for audio classification

---

## Project Structure

birdObservationPipeline/
│
├── ingestion/ # Taxonomy ingestion
├── processing/ # Audio upload and classification
├── reports/ # CSV report generation
├── logs/ # Snakemake marker files
├── audio_in/ # Input audio files
├── Snakefile # Snakemake pipeline definition
├── docker-compose.yml
├── requirements.txt
└── README.md

---

## Setup Instructions

### 1. Start required services

All required services (MongoDB, Kafka, MinIO) are started using Docker Compose.

```bash
docker compose up -d

Verify that containers are running:

docker ps

2. Create and activate a virtual environment
python -m venv venv

Activate the virtual environment (Windows):

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

Running the Pipeline

The entire pipeline can be executed with a single command using Snakemake.

snakemake -F --cores all

This command performs the following actions in sequence:

Fetches bird taxonomy data

Uploads audio files to MinIO

Classifies audio recordings using an external API

Generates a CSV classification report

Outputs

After successful execution, the following outputs are produced:

Bird taxonomy stored in MongoDB (species collection)

Uploaded audio files stored in MinIO

Audio classification results stored in MongoDB (audio_classification collection)

CSV report generated at:

reports/audio_classification_report.csv


If the external API returns an error (for example, 413 Request Entity Too Large), the error is logged in MongoDB and the pipeline continues processing remaining files.

Notes on Error Handling

The pipeline is designed to be robust:

API errors do not interrupt pipeline execution

All failures are logged and stored for inspection

Successful and failed classifications are both recorded

Conclusion

This project demonstrates:

Integration of multiple distributed systems

Processing of real (non-mock) data

Automated and reproducible workflows using Snakemake

Robust error handling in a data pipeline context

The entire system can be reproduced and executed with a single command.