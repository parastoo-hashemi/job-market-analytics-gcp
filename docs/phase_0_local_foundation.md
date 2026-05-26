# Phase 0 — Local Foundation

## Goal

Build a realistic local PostgreSQL source system that simulates an operational recruitment platform before moving to Google Cloud.

This phase proves that the source system has:

- a normalized schema
- realistic synthetic data
- repeatable loading scripts
- validation checks
- analytics-ready relationships

---

## Source System

The local PostgreSQL database represents a recruitment/job-market platform.

Core entities:

- `companies`
- `jobs`
- `candidates`
- `skills`
- `job_skills`
- `candidate_skills`
- `applications`
- `application_events`

---

## Local Architecture

```text
Python seed generator
        ↓
CSV seed files
        ↓
PostgreSQL source database
        ↓
Validation scripts
        ↓
Analytics SQL checks
```

---

## Database Design

The schema is normalized and designed to support both operational workflows and downstream analytics.

Main relationships:

- One company can post many jobs.
- One job can receive many applications.
- One candidate can submit many applications.
- One application can have many lifecycle events.
- Jobs and skills have a many-to-many relationship through `job_skills`.
- Candidates and skills have a many-to-many relationship through `candidate_skills`.

This structure supports analytics such as:

- skill demand
- hiring funnels
- company hiring activity
- remote, hybrid, and on-site job distribution
- candidate-job skill coverage

---

## Tables

### `companies`

Stores company metadata:

- company name
- industry
- country
- city
- company size
- creation timestamp

### `jobs`

Stores job postings linked to companies.

Main fields:

- job title
- seniority level
- employment type
- work mode
- country
- city
- salary range
- posting date
- closing date
- job status

### `candidates`

Stores candidate profile information.

Main fields:

- location
- years of experience
- education level
- creation timestamp

### `skills`

Stores the skill catalog.

Main fields:

- skill name
- skill category

### `job_skills`

Bridge table between jobs and skills.

Purpose:

- models required and preferred skills for each job
- supports skill demand analytics
- supports job requirement analysis

### `candidate_skills`

Bridge table between candidates and skills.

Purpose:

- models candidate skill profiles
- stores proficiency level
- stores years of experience per skill
- supports skill coverage and skill gap analytics

### `applications`

Stores job applications submitted by candidates.

Main fields:

- job ID
- candidate ID
- application status
- applied timestamp
- updated timestamp

### `application_events`

Stores the lifecycle of each application.

Example events:

- `applied`
- `recruiter_screen`
- `technical_interview`
- `final_interview`
- `offer`
- `rejected`
- `withdrawn`

This event table is important because it supports funnel analytics.

---

## Synthetic Data

Seed data is generated using Python.

Approximate generated data volume:

| Table | Approx. Rows |
|---|---:|
| `companies` | 200 |
| `jobs` | 2,000 |
| `candidates` | 5,000 |
| `skills` | 20 |
| `job_skills` | ~10,000 |
| `candidate_skills` | ~25,000 |
| `applications` | 20,000 |
| `application_events` | 30,000+ |

The synthetic data is generated with business rules, not only random values.

Implemented logic:

- each company has a realistic industry, country, city, and size
- each job belongs to a company
- each job has multiple required or preferred skills
- each candidate has multiple skills
- each application belongs to one candidate and one job
- each application can generate multiple lifecycle events
- hiring funnel probabilities control how many applications reach each stage
- only a small percentage of applications reach offer stage
- salary ranges are generated consistently
- job location is aligned with company location

---

## Local Commands

### Start PostgreSQL

```bash
docker compose up -d
```

### Recreate schema

```bash
docker exec -i job_market_postgres psql -U job_user -d job_market < sql/postgres/01_create_tables.sql
docker exec -i job_market_postgres psql -U job_user -d job_market < sql/postgres/02_create_indexes.sql
```

### Generate seed data

```bash
python scripts/generate_seed_data.py
```

### Load seed data into PostgreSQL

```bash
python scripts/load_local_postgres.py
```

### Validate source data

```bash
python scripts/validate_source_data.py
```

### Run analytics checks

```bash
docker exec -i job_market_postgres psql -U job_user -d job_market < sql/postgres/03_analytics_checks.sql
```

---

## Validation Checks

The validation script checks basic source data quality before the data moves to the cloud pipeline.

Implemented checks:

- row counts for core tables
- jobs without valid company references
- applications without valid job references
- applications without valid candidate references
- application events without valid application references
- invalid salary ranges where `salary_min > salary_max`

Expected result:

```text
Source data validation passed.
```

---

## Local Analytics Checks

The local analytics SQL file validates that the source database can answer real business questions.

Implemented analytics checks:

- row counts by table
- top hiring countries
- jobs by work mode
- most requested skills
- applications per job
- application funnel
- company hiring activity
- candidate skill coverage versus job requirements

These queries preview the future BigQuery mart layer.

---

## ERD

The entity relationship diagram was generated using DBeaver.

The ERD confirms:

- primary keys are defined
- foreign keys are working
- bridge tables correctly model many-to-many relationships
- application events correctly link to applications
- the schema supports analytical joins

The ERD screenshot should be saved under:

```text
screenshots/
```

Recommended filename:

```text
screenshots/phase_0_erd.png
```

---

## Completed Work

- Dockerized PostgreSQL source database
- Normalized operational schema
- Primary key and foreign key relationships
- Indexes for analytical joins and filters
- Synthetic recruitment data generator
- CSV-based local seed workflow
- PostgreSQL bulk loader
- Source validation script
- Local analytics SQL checks
- Candidate skill modeling
- DBeaver ERD review

---

## Why This Phase Matters

This phase creates the operational source system for the future CDC pipeline.

Before using Google Datastream, Google Cloud Storage, BigQuery, Dataform, or Looker Studio, the source database must be realistic and reliable.

This local foundation ensures that the cloud pipeline will ingest meaningful operational data instead of empty demo tables.

---

## Next Phase

Phase 1 will move the project from local-only development to Google Cloud ingestion.

Planned next steps:

1. Prepare PostgreSQL for CDC.
2. Configure Google Cloud project.
3. Create Google Cloud Storage raw bucket.
4. Configure Google Datastream connection profile.
5. Replicate PostgreSQL changes into GCS.
6. Document CDC setup with screenshots.