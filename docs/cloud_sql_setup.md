# Cloud SQL PostgreSQL Setup

## Goal

Create a managed PostgreSQL source database on Google Cloud for Datastream CDC replication.

The local PostgreSQL database remains the development source. Cloud SQL is used as the cloud-hosted CDC source for the production-like pipeline.

---

## Instance

```text
Instance name: job-market-postgres
Database version: PostgreSQL 16
Region: europe-west1
Edition: Enterprise
Tier: db-custom-1-3840
Storage: 10GB SSD
Availability: zonal
```

---

## Database

```text
Database name: job_market
User: job_user
```

---

## Logical Decoding

Cloud SQL was created with logical decoding enabled:

```bash
--database-flags=cloudsql.logical_decoding=on
```

This is required for PostgreSQL CDC replication with Datastream.

---

## Create Instance

```bash
PROJECT_ID=$(gcloud config get-value project)
REGION="europe-west1"
INSTANCE_NAME="job-market-postgres"
DB_NAME="job_market"
DB_USER="job_user"
DB_PASSWORD="job_password"

gcloud sql instances create $INSTANCE_NAME \
  --database-version=POSTGRES_16 \
  --edition=ENTERPRISE \
  --tier=db-custom-1-3840 \
  --region=$REGION \
  --storage-size=10GB \
  --storage-type=SSD \
  --availability-type=zonal \
  --database-flags=cloudsql.logical_decoding=on
```

---

## Create Database

```bash
gcloud sql databases create $DB_NAME \
  --instance=$INSTANCE_NAME
```

---

## Create User

```bash
gcloud sql users create $DB_USER \
  --instance=$INSTANCE_NAME \
  --password=$DB_PASSWORD
```

---

## Verify Instance

```bash
gcloud sql instances describe $INSTANCE_NAME \
  --format="value(name,state,databaseVersion,region)"
```

Expected state:

```text
RUNNABLE
```

---

## Cost Note

This instance should be stopped when not actively working on the project to reduce cost.

Stop:

```bash
gcloud sql instances patch job-market-postgres --activation-policy=NEVER
```

Start:

```bash
gcloud sql instances patch job-market-postgres --activation-policy=ALWAYS
```