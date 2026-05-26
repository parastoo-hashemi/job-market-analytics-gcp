# Phase 2 — Google Cloud Foundation

## Goal

Create the Google Cloud foundation for the CDC pipeline.

This phase prepares:

- Google Cloud project
- required APIs
- Google Cloud Storage raw bucket
- Datastream setup path

---

## Target Cloud Architecture

```text
Local PostgreSQL
        ↓
Google Datastream
        ↓
Google Cloud Storage raw zone
        ↓
BigQuery raw dataset
        ↓
Dataform transformations
        ↓
Looker Studio dashboard
```

---

## Required Google Cloud Services

- Google Datastream
- Google Cloud Storage
- BigQuery
- Dataform
- IAM

Datastream supports PostgreSQL as a CDC source and can write changes to Cloud Storage. Cloud Storage destinations are configured through a bucket and optional prefix. PostgreSQL sources require logical replication, publication, and a replication slot. 

---

## Naming Convention

Use consistent names across the project.

```text
Project name: job-market-analytics-gcp
Region: europe-west1
GCS raw bucket: job-market-analytics-raw-<unique-suffix>
Datastream stream: postgres-to-gcs-job-market
Datastream source profile: postgres-source-job-market
Datastream destination profile: gcs-destination-job-market
GCS prefix: raw/datastream/job_market
```

---

## Current Local Source Connection

```text
host: localhost
port: 5433
database: job_market
user: datastream_user
password: datastream_password
publication: datastream_publication
```

Important: local PostgreSQL is not directly reachable from Google Datastream unless a network path is provided.

For a real Datastream connection, one of these approaches is needed:

1. Use Cloud SQL for PostgreSQL.
2. Expose local PostgreSQL temporarily through a secure tunnel.
3. Run PostgreSQL on a small cloud VM.

For this portfolio project, the recommended clean path is:

```text
Cloud SQL for PostgreSQL → Datastream → GCS
```

This keeps the project production-like and avoids messy local networking.

---

## Next Steps

1. Install and authenticate Google Cloud CLI.
2. Create or select Google Cloud project.
3. Enable required APIs.
4. Create GCS raw bucket.
5. Decide source deployment path:
   - Cloud SQL PostgreSQL, recommended
   - or local PostgreSQL with tunnel, not recommended for portfolio
6. Create Datastream connection profiles.
7. Create Datastream stream.