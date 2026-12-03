-- Runs in the plugin's own schema, as the plugin's own database role.
CREATE TABLE scan_runs (
    id         BIGSERIAL PRIMARY KEY,
    packages   INT NOT NULL,
    findings   INT NOT NULL,
    cached     INT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX scan_runs_created_at ON scan_runs (created_at);
