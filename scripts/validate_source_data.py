import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

CHECKS = {
    "companies_count": "SELECT COUNT(*) FROM companies;",
    "jobs_count": "SELECT COUNT(*) FROM jobs;",
    "candidates_count": "SELECT COUNT(*) FROM candidates;",
    "applications_count": "SELECT COUNT(*) FROM applications;",
    "application_events_count": "SELECT COUNT(*) FROM application_events;",

    "jobs_without_company": """
        SELECT COUNT(*)
        FROM jobs j
        LEFT JOIN companies c ON j.company_id = c.company_id
        WHERE c.company_id IS NULL;
    """,

    "applications_without_job": """
        SELECT COUNT(*)
        FROM applications a
        LEFT JOIN jobs j ON a.job_id = j.job_id
        WHERE j.job_id IS NULL;
    """,

    "applications_without_candidate": """
        SELECT COUNT(*)
        FROM applications a
        LEFT JOIN candidates c ON a.candidate_id = c.candidate_id
        WHERE c.candidate_id IS NULL;
    """,

    "events_without_application": """
        SELECT COUNT(*)
        FROM application_events e
        LEFT JOIN applications a ON e.application_id = a.application_id
        WHERE a.application_id IS NULL;
    """,

    "invalid_salary_ranges": """
        SELECT COUNT(*)
        FROM jobs
        WHERE salary_min > salary_max;
    """,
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
    failures = []

    with connect() as conn:
        with conn.cursor() as cursor:
            for check_name, query in CHECKS.items():
                cursor.execute(query)
                result = cursor.fetchone()[0]

                print(f"{check_name}: {result}")

                if check_name.endswith("_without_company") and result != 0:
                    failures.append(check_name)
                if check_name.endswith("_without_job") and result != 0:
                    failures.append(check_name)
                if check_name.endswith("_without_candidate") and result != 0:
                    failures.append(check_name)
                if check_name.endswith("_without_application") and result != 0:
                    failures.append(check_name)
                if check_name == "invalid_salary_ranges" and result != 0:
                    failures.append(check_name)

    if failures:
        raise ValueError(f"Validation failed: {failures}")

    print("Source data validation passed.")


if __name__ == "__main__":
    main()