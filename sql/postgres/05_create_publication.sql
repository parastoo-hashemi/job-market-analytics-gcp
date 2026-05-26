DROP PUBLICATION IF EXISTS datastream_publication;

CREATE PUBLICATION datastream_publication
FOR TABLE
    companies,
    jobs,
    candidates,
    skills,
    job_skills,
    candidate_skills,
    applications,
    application_events;