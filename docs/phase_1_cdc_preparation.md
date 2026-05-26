# Phase 1 — CDC Preparation

## Goal

Prepare the local PostgreSQL source database for Change Data Capture replication into Google Cloud Datastream.

This phase focuses only on CDC readiness.

No Google Cloud resources are created yet.

---

## CDC Concept

Change Data Capture tracks inserts, updates, and deletes from the source database so downstream systems can receive changes without doing full table reloads.

For PostgreSQL, CDC requires logical replication.

---

## Local PostgreSQL CDC Settings

Logical replication was enabled in `docker-compose.yml` using PostgreSQL runtime parameters:

```yaml
command:
  - "postgres"
  - "-c"
  - "wal_level=logical"
  - "-c"
  - "max_replication_slots=10"
  - "-c"
  - "max_wal_senders=10"
```

### Settings

| Setting | Value | Purpose |
|---|---:|---|
| `wal_level` | `logical` | Enables logical decoding for CDC |
| `max_replication_slots` | `10` | Allows replication slots for CDC consumers |
| `max_wal_senders` | `10` | Allows WAL sender processes for replication |

---

## CDC User

A dedicated replication user was created:

```text
datastream_user
```

This user has:

- login permission
- replication permission
- connect permission on the `job_market` database
- usage permission on the `public` schema
- select permission on source tables

The setup file is:

```text
sql/postgres/04_create_cdc_user.sql
```

---

## CDC Publication

A PostgreSQL publication was created:

```text
datastream_publication
```

The publication includes these source tables:

- `companies`
- `jobs`
- `candidates`
- `skills`
- `job_skills`
- `candidate_skills`
- `applications`
- `application_events`

The setup file is:

```text
sql/postgres/05_create_publication.sql
```

---

## Verification Commands

Check logical replication settings:

```sql
SHOW wal_level;
SHOW max_replication_slots;
SHOW max_wal_senders;
```

Check CDC user:

```sql
\du datastream_user
```

Check publication:

```sql
SELECT pubname FROM pg_publication;
```

Check publication tables:

```sql
SELECT
    pubname,
    schemaname,
    tablename
FROM pg_publication_tables
WHERE pubname = 'datastream_publication'
ORDER BY tablename;
```

---

## Automated CDC Readiness Check

A Python script verifies that the PostgreSQL source is ready for CDC:

```text
scripts/check_cdc_readiness.py
```

Run:

```bash
python scripts/check_cdc_readiness.py
```

Expected result:

```text
CDC readiness check passed.
```

---

## Completed Work

- Enabled logical replication in PostgreSQL
- Configured WAL settings
- Created dedicated CDC replication user
- Granted CDC user required permissions
- Created PostgreSQL publication for source tables
- Added automated CDC readiness validation script

---

## Next Step

The next phase will create the Google Cloud foundation:

1. Google Cloud project setup
2. Required API enablement
3. Google Cloud Storage raw bucket
4. Datastream connection profile
5. Datastream stream from PostgreSQL to GCS