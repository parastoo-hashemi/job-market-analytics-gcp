DROP TABLE IF EXISTS application_events;
DROP TABLE IF EXISTS applications;
DROP TABLE IF EXISTS job_skills;
DROP TABLE IF EXISTS skills;
DROP TABLE IF EXISTS jobs;
DROP TABLE IF EXISTS candidates;
DROP TABLE IF EXISTS companies;

CREATE TABLE companies (
    company_id SERIAL PRIMARY KEY,
    company_name TEXT NOT NULL,
    industry TEXT NOT NULL,
    country TEXT NOT NULL,
    city TEXT NOT NULL,
    company_size TEXT NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE candidates (
    candidate_id SERIAL PRIMARY KEY,
    country TEXT NOT NULL,
    city TEXT NOT NULL,
    years_experience NUMERIC(4,1),
    education_level TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE jobs (
    job_id SERIAL PRIMARY KEY,
    company_id INT NOT NULL REFERENCES companies(company_id),
    job_title TEXT NOT NULL,
    seniority_level TEXT NOT NULL,
    employment_type TEXT NOT NULL,
    work_mode TEXT NOT NULL,
    country TEXT NOT NULL,
    city TEXT NOT NULL,
    salary_min NUMERIC(10,2),
    salary_max NUMERIC(10,2),
    posted_at TIMESTAMP NOT NULL,
    closed_at TIMESTAMP,
    status TEXT NOT NULL
);

CREATE TABLE skills (
    skill_id SERIAL PRIMARY KEY,
    skill_name TEXT NOT NULL UNIQUE,
    skill_category TEXT NOT NULL
);

CREATE TABLE job_skills (
    job_id INT NOT NULL REFERENCES jobs(job_id),
    skill_id INT NOT NULL REFERENCES skills(skill_id),
    importance_level TEXT NOT NULL,
    PRIMARY KEY (job_id, skill_id)
);

CREATE TABLE applications (
    application_id SERIAL PRIMARY KEY,
    job_id INT NOT NULL REFERENCES jobs(job_id),
    candidate_id INT NOT NULL REFERENCES candidates(candidate_id),
    application_status TEXT NOT NULL,
    applied_at TIMESTAMP NOT NULL,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE application_events (
    event_id SERIAL PRIMARY KEY,
    application_id INT NOT NULL REFERENCES applications(application_id),
    event_type TEXT NOT NULL,
    event_timestamp TIMESTAMP NOT NULL,
    event_notes TEXT
);

CREATE TABLE candidate_skills (
    candidate_id INT NOT NULL REFERENCES candidates(candidate_id),
    skill_id INT NOT NULL REFERENCES skills(skill_id),
    proficiency_level TEXT NOT NULL,
    years_experience NUMERIC(4,1),
    PRIMARY KEY (candidate_id, skill_id)
);