from pathlib import Path
import random
import pandas as pd
from faker import Faker

fake = Faker()
random.seed(42)
Faker.seed(42)

BASE_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = BASE_DIR / "data" / "seed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

N_COMPANIES = 200
N_JOBS = 2_000
N_CANDIDATES = 5_000
N_APPLICATIONS = 20_000

COUNTRIES_CITIES = {
    "Italy": ["Turin", "Milan", "Rome", "Bologna"],
    "Germany": ["Berlin", "Munich", "Hamburg"],
    "France": ["Paris", "Lyon", "Nice"],
    "Netherlands": ["Amsterdam", "Rotterdam", "Eindhoven"],
    "Spain": ["Madrid", "Barcelona", "Valencia"],
}

INDUSTRIES = ["Technology", "Finance", "Healthcare", "Retail", "Manufacturing", "Consulting"]
COMPANY_SIZES = ["1-50", "51-200", "201-1000", "1001-5000", "5000+"]
WORK_MODES = ["Remote", "Hybrid", "On-site"]
SENIORITY = ["Intern", "Junior", "Mid", "Senior", "Lead"]
EMPLOYMENT_TYPES = ["Full-time", "Part-time", "Contract", "Internship"]
EDUCATION_LEVELS = ["High School", "Bachelor", "Master", "PhD"]

SKILLS = [
    ("Python", "Programming"),
    ("SQL", "Data"),
    ("PostgreSQL", "Database"),
    ("BigQuery", "Cloud Data Warehouse"),
    ("Google Cloud Storage", "Cloud"),
    ("Dataform", "Analytics Engineering"),
    ("Looker Studio", "BI"),
    ("Docker", "DevOps"),
    ("Git", "Software Engineering"),
    ("dbt", "Analytics Engineering"),
    ("Airflow", "Orchestration"),
    ("Spark", "Big Data"),
    ("Java", "Programming"),
    ("JavaScript", "Programming"),
    ("React", "Frontend"),
    ("FastAPI", "Backend"),
    ("Machine Learning", "AI"),
    ("Data Visualization", "BI"),
    ("ETL", "Data Engineering"),
    ("Data Modeling", "Data Engineering"),
]

JOB_TITLES = [
    "Data Engineer",
    "Analytics Engineer",
    "Cloud Data Engineer",
    "BI Analyst",
    "Data Analyst",
    "Backend Developer",
    "Machine Learning Engineer",
    "Full Stack Developer",
]

EVENT_FLOW = [
    ("applied", 1.00),
    ("recruiter_screen", 0.45),
    ("technical_interview", 0.25),
    ("final_interview", 0.10),
    ("offer", 0.04),
]


def random_location():
    country = random.choice(list(COUNTRIES_CITIES.keys()))
    city = random.choice(COUNTRIES_CITIES[country])
    return country, city


def generate_companies():
    rows = []
    for company_id in range(1, N_COMPANIES + 1):
        country, city = random_location()
        rows.append({
            "company_id": company_id,
            "company_name": fake.company(),
            "industry": random.choice(INDUSTRIES),
            "country": country,
            "city": city,
            "company_size": random.choice(COMPANY_SIZES),
            "created_at": fake.date_time_between(start_date="-3y", end_date="-1y"),
        })
    return pd.DataFrame(rows)


def generate_candidates():
    rows = []
    for candidate_id in range(1, N_CANDIDATES + 1):
        country, city = random_location()
        rows.append({
            "candidate_id": candidate_id,
            "country": country,
            "city": city,
            "years_experience": round(max(0, random.gauss(5, 3)), 1),
            "education_level": random.choice(EDUCATION_LEVELS),
            "created_at": fake.date_time_between(start_date="-2y", end_date="now"),
        })
    return pd.DataFrame(rows)


def generate_skills():
    return pd.DataFrame([
        {"skill_id": i + 1, "skill_name": skill, "skill_category": category}
        for i, (skill, category) in enumerate(SKILLS)
    ])


def generate_jobs(companies):
    rows = []
    for job_id in range(1, N_JOBS + 1):
        company = companies.sample(1).iloc[0]
        posted_at = fake.date_time_between(start_date="-18mo", end_date="now")
        status = random.choices(["Open", "Closed"], weights=[0.35, 0.65])[0]
        closed_at = None
        if status == "Closed":
            closed_at = posted_at + pd.Timedelta(days=random.randint(20, 120))

        salary_min = random.randint(25_000, 80_000)
        salary_max = salary_min + random.randint(10_000, 60_000)

        rows.append({
            "job_id": job_id,
            "company_id": int(company["company_id"]),
            "job_title": random.choice(JOB_TITLES),
            "seniority_level": random.choice(SENIORITY),
            "employment_type": random.choice(EMPLOYMENT_TYPES),
            "work_mode": random.choices(WORK_MODES, weights=[0.35, 0.45, 0.20])[0],
            "country": company["country"],
            "city": company["city"],
            "salary_min": salary_min,
            "salary_max": salary_max,
            "posted_at": posted_at,
            "closed_at": closed_at,
            "status": status,
        })
    return pd.DataFrame(rows)


def generate_job_skills(jobs, skills):
    rows = []
    for _, job in jobs.iterrows():
        n_skills = random.randint(3, 7)
        selected_skills = skills.sample(n_skills)
        for _, skill in selected_skills.iterrows():
            rows.append({
                "job_id": int(job["job_id"]),
                "skill_id": int(skill["skill_id"]),
                "importance_level": random.choices(
                    ["Required", "Preferred"],
                    weights=[0.7, 0.3],
                )[0],
            })
    return pd.DataFrame(rows)


def generate_applications(jobs, candidates):
    rows = []
    for application_id in range(1, N_APPLICATIONS + 1):
        job = jobs.sample(1).iloc[0]
        candidate = candidates.sample(1).iloc[0]
        applied_at = max(
            job["posted_at"],
            fake.date_time_between(start_date="-18mo", end_date="now")
        )

        rows.append({
            "application_id": application_id,
            "job_id": int(job["job_id"]),
            "candidate_id": int(candidate["candidate_id"]),
            "application_status": "applied",
            "applied_at": applied_at,
            "updated_at": applied_at,
        })
    return pd.DataFrame(rows)


def generate_application_events(applications):
    rows = []
    event_id = 1

    for _, app in applications.iterrows():
        last_timestamp = app["applied_at"]
        final_status = "applied"

        for event_type, probability in EVENT_FLOW:
            if random.random() <= probability:
                event_timestamp = last_timestamp + pd.Timedelta(days=random.randint(0, 20))
                rows.append({
                    "event_id": event_id,
                    "application_id": int(app["application_id"]),
                    "event_type": event_type,
                    "event_timestamp": event_timestamp,
                    "event_notes": None,
                })
                event_id += 1
                last_timestamp = event_timestamp
                final_status = event_type

        if final_status != "offer" and random.random() < 0.35:
            final_status = "rejected"
            last_timestamp = last_timestamp + pd.Timedelta(days=random.randint(1, 15))
            rows.append({
                "event_id": event_id,
                "application_id": int(app["application_id"]),
                "event_type": "rejected",
                "event_timestamp": last_timestamp,
                "event_notes": None,
            })
            event_id += 1

    return pd.DataFrame(rows)

def generate_candidate_skills(candidates, skills):
    rows = []

    for _, candidate in candidates.iterrows():
        n_skills = random.randint(2, 8)

        selected_skills = skills.sample(n_skills)

        for _, skill in selected_skills.iterrows():
            rows.append({
                "candidate_id": int(candidate["candidate_id"]),
                "skill_id": int(skill["skill_id"]),
                "proficiency_level": random.choice(
                    ["Beginner", "Intermediate", "Advanced", "Expert"]
                ),
                "years_experience": round(
                    max(0.5, random.gauss(3, 2)),
                    1
                ),
            })

    return pd.DataFrame(rows)

def save_csv(df, name):
    path = OUTPUT_DIR / f"{name}.csv"
    df.to_csv(path, index=False)
    print(f"Saved {len(df):,} rows -> {path}")


def main():
    companies = generate_companies()
    candidates = generate_candidates()
    skills = generate_skills()
    jobs = generate_jobs(companies)
    job_skills = generate_job_skills(jobs, skills)
    candidate_skills = generate_candidate_skills(candidates, skills)
    applications = generate_applications(jobs, candidates)
    application_events = generate_application_events(applications)

    save_csv(companies, "companies")
    save_csv(candidates, "candidates")
    save_csv(skills, "skills")
    save_csv(jobs, "jobs")
    save_csv(job_skills, "job_skills")
    save_csv(candidate_skills, "candidate_skills")
    save_csv(applications, "applications")
    save_csv(application_events, "application_events")


if __name__ == "__main__":
    main()