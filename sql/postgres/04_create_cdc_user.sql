DO $$
BEGIN
    IF NOT EXISTS (
        SELECT FROM pg_roles WHERE rolname = 'datastream_user'
    ) THEN
        CREATE ROLE datastream_user
        WITH LOGIN PASSWORD 'datastream_password'
        REPLICATION;
    END IF;
END
$$;

GRANT CONNECT ON DATABASE job_market TO datastream_user;

GRANT USAGE ON SCHEMA public TO datastream_user;

GRANT SELECT ON ALL TABLES IN SCHEMA public TO datastream_user;

ALTER DEFAULT PRIVILEGES IN SCHEMA public
GRANT SELECT ON TABLES TO datastream_user;