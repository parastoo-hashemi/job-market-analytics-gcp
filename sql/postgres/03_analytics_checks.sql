-- Row counts
SELECT 'companies' AS table_name, COUNT(*) FROM companies
UNION ALL SELECT 'jobs', COUNT(*) FROM jobs
UNION ALL SELECT 'candidates', COUNT(*) FROM candidates
UNION ALL SELECT 'skills', COUNT(*) FROM skills
UNION ALL SELECT 'job_skills', COUNT(*) FROM job_skills
UNION ALL SELECT 'candidate_skills', COUNT(*) FROM candidate_skills
UNION ALL SELECT 'applications', COUNT(*) FROM applications
UNION ALL SELECT 'application_events', COUNT(*) FROM application_events;

-- Top hiring countries
SELECT country, COUNT(*) AS job_count
FROM jobs
GROUP BY country
ORDER BY job_count DESC;

-- Jobs by work mode
SELECT work_mode, COUNT(*) AS job_count
FROM jobs
GROUP BY work_mode
ORDER BY job_count DESC;

-- Most requested skills
SELECT
    s.skill_name,
    COUNT(*) AS requested_count
FROM job_skills js
JOIN skills s ON js.skill_id = s.skill_id
GROUP BY s.skill_name
ORDER BY requested_count DESC
LIMIT 10;

-- Applications per job
SELECT
    j.job_id,
    j.job_title,
    COUNT(a.application_id) AS application_count
FROM jobs j
LEFT JOIN applications a ON j.job_id = a.job_id
GROUP BY j.job_id, j.job_title
ORDER BY application_count DESC
LIMIT 10;

-- Application funnel
SELECT
    event_type,
    COUNT(*) AS event_count
FROM application_events
GROUP BY event_type
ORDER BY event_count DESC;

-- Company hiring activity
SELECT
    c.company_name,
    COUNT(j.job_id) AS job_count,
    COUNT(a.application_id) AS application_count
FROM companies c
LEFT JOIN jobs j ON c.company_id = j.company_id
LEFT JOIN applications a ON j.job_id = a.job_id
GROUP BY c.company_name
ORDER BY job_count DESC, application_count DESC
LIMIT 10;

-- Candidate skill coverage versus job requirements
SELECT
    a.application_id,
    j.job_id,
    COUNT(DISTINCT js.skill_id) AS required_skills,
    COUNT(DISTINCT cs.skill_id) AS matched_skills,
    ROUND(
        COUNT(DISTINCT cs.skill_id)::NUMERIC
        / NULLIF(COUNT(DISTINCT js.skill_id), 0),
        2
    ) AS skill_coverage_ratio
FROM applications a
JOIN jobs j ON a.job_id = j.job_id
JOIN job_skills js ON j.job_id = js.job_id
LEFT JOIN candidate_skills cs
    ON a.candidate_id = cs.candidate_id
    AND js.skill_id = cs.skill_id
GROUP BY a.application_id, j.job_id
ORDER BY skill_coverage_ratio DESC
LIMIT 20;