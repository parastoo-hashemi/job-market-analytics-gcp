# Job Market Analytics Platform on Google Cloud

Cloud-native analytics platform for recruitment and job-market intelligence built with PostgreSQL, Google Cloud, BigQuery, Dataform, and Looker Studio.

## Project Overview

This project simulates a production recruitment platform and builds an end-to-end analytics pipeline using modern cloud data engineering practices.

Operational recruitment data is stored in PostgreSQL and replicated into Google Cloud using Change Data Capture (CDC). The pipeline lands raw data in Google Cloud Storage, models it in BigQuery, transforms it with Dataform, and exposes analytics dashboards through Looker Studio.

---

## Architecture

text PostgreSQL     ↓ Google Datastream (CDC)     ↓ Google Cloud Storage (Raw Zone)     ↓ BigQuery (Raw → Staging → Mart)     ↓ Dataform Transformations + Assertions     ↓ Looker Studio Dashboards 

---

## Tech Stack

- Python
- PostgreSQL
- Google Datastream
- Google Cloud Storage
- BigQuery
- Dataform
- Looker Studio

---

## Business Context

The platform models a recruitment/job-market system with operational entities such as:

- companies
- jobs
- candidates
- applications
- skills
- application_events

The analytics layer supports reporting on:

- hiring trends
- skill demand
- application funnel conversion
- remote vs hybrid vs on-site distribution
- company hiring activity
- candidate skill coverage

---

## Current Progress

### Phase 0 — Local Foundation
- [x] PostgreSQL schema
- [x] Dockerized local PostgreSQL
- [x] Synthetic seed data generator
- [x] Bulk CSV loading into PostgreSQL
- [x] Source data validation checks
- [ ] Initial ERD diagram
- [ ] Cloud ingestion pipeline

---

## Local Setup

### Start PostgreSQL

bash docker compose up -d 

### Generate seed data

bash python scripts/generate_seed_data.py 

### Load data into PostgreSQL

bash python scripts/load_local_postgres.py 

### Validate source data

bash python scripts/validate_source_data.py 

---

## Planned Warehouse Layers

### Raw
CDC-replicated operational tables from PostgreSQL.

### Staging
Cleaned and standardized models.

### Mart
Business-ready analytical models and KPIs.

---

## Planned KPIs

- Top hiring countries and cities
- Most requested skills
- Jobs by work mode
- Applications per job
- Hiring funnel conversion
- Company hiring trends
- Candidate skill gap analysis

---

## Repository Structure

```text
job-market-analytics-gcp/
├── data/
├── diagrams/
├── docs/
├── scripts/
├── sql/
├── dataform/
└── screenshots/
```