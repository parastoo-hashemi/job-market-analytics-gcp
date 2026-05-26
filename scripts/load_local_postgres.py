from pathlib import Path
import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parents[1]
SEED_DIR = BASE_DIR / "data" / "seed"

TABLES = [
    "companies",
    "candidates",
    "skills",
    "jobs",
    "job_skills",
    "candidate_skills",
    "applications",
    "application_events",
]


def connect():
    return psycopg.connect(
        host=os.getenv("POSTGRES_HOST"),
        port=os.getenv("POSTGRES_PORT"),
        dbname=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
    )


def load_table(cursor, table_name):
    csv_path = SEED_DIR / f"{table_name}.csv"

    with open(csv_path, "r") as f:
        with cursor.copy(f"COPY {table_name} FROM STDIN WITH CSV HEADER") as copy:
            for line in f:
                copy.write(line)

    print(f"Loaded {table_name}")


def main():
    with connect() as conn:
        with conn.cursor() as cursor:
            cursor.execute("""
            TRUNCATE
                application_events,
                applications,
                candidate_skills,
                job_skills,
                skills,
                jobs,
                candidates,
                companies
            RESTART IDENTITY CASCADE;
            """)
            for table in TABLES:
                load_table(cursor, table)

        conn.commit()

    print("All seed data loaded successfully.")


if __name__ == "__main__":
    main()