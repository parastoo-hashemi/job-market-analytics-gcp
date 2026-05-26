# GCS Raw Bucket Setup

## Goal

Create the raw landing zone for PostgreSQL CDC data replicated by Google Datastream.

---

## Bucket

The raw bucket follows this naming pattern:

```text
job-market-analytics-raw-<project-id>
```

The bucket is created in:

```text
europe-west1
```

---

## Create Bucket

```bash
PROJECT_ID=$(gcloud config get-value project)
BUCKET_NAME="job-market-analytics-raw-${PROJECT_ID}"

gcloud storage buckets create gs://$BUCKET_NAME \
  --location=europe-west1 \
  --uniform-bucket-level-access
```

---

## Raw Prefix Structure

Cloud Storage uses object prefixes.

The logical raw zone is:

```text
raw/datastream/job_market/
```

Placeholder files were uploaded to create visible prefixes:

```bash
echo "" > .keep
gcloud storage cp .keep gs://$BUCKET_NAME/raw/.keep
gcloud storage cp .keep gs://$BUCKET_NAME/raw/datastream/.keep
gcloud storage cp .keep gs://$BUCKET_NAME/raw/datastream/job_market/.keep
rm .keep
```

---

## Verify

```bash
gcloud storage ls -r gs://$BUCKET_NAME/raw/
```

Expected logical structure:

```text
gs://<bucket>/raw/.keep
gs://<bucket>/raw/datastream/.keep
gs://<bucket>/raw/datastream/job_market/.keep
```

---

## Note

`gcloud storage folders create` requires a bucket with hierarchical namespace enabled.

This project uses a standard Cloud Storage bucket, so logical folders are represented by object prefixes instead.