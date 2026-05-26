import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

CHECKS = {
    "wal_level": "SHOW wal_level;",
    "max_replication_slots": "SHOW max_replication_slots;",
    "max_wal_senders": "SHOW max_wal_senders;",
    "publication_exists": """
        SELECT COUNT(*)
        FROM pg_publication
        WHERE pubname = 'datastream_publication';
    """,
    "publication_table_count": """
        SELECT COUNT(*)
        FROM pg_publication_tables
        WHERE pubname = 'datastream_publication';
    """,
    "replication_user_exists": """
        SELECT COUNT(*)
        FROM pg_roles
        WHERE rolname = 'datastream_user'
          AND rolreplication = true;
    """
}


def connect():
    return psycopg.connect(
        host=os.getenv("POSTGRES_HOST"),
        port=os.getenv("POSTGRES_PORT"),
        dbname=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
    )


def main():
    expected = {
        "wal_level": "logical",
        "publication_exists": 1,
        "publication_table_count": 8,
        "replication_user_exists": 1,
    }

    failures = []

    with connect() as conn:
        with conn.cursor() as cursor:
            for check_name, query in CHECKS.items():
                cursor.execute(query)
                result = cursor.fetchone()[0]
                print(f"{check_name}: {result}")

                if check_name in expected and result != expected[check_name]:
                    failures.append((check_name, result, expected[check_name]))

    if failures:
        raise ValueError(f"CDC readiness check failed: {failures}")

    print("CDC readiness check passed.")


if __name__ == "__main__":
    main()