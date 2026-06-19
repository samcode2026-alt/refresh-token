-- Sample table definition for reference
CREATE TABLE subscriptions (
    subscription_id VARCHAR(255) PRIMARY KEY,
    refresh_token   TEXT        NOT NULL,
    created_at      TIMESTAMP   DEFAULT NOW(),
    updated_at      TIMESTAMP   DEFAULT NOW()
);

-- Sample rows
INSERT INTO subscriptions (subscription_id, refresh_token) VALUES
    ('sub_001', 'rt_sample_token_abc123'),
    ('sub_002', 'rt_sample_token_def456');

-- The query used by the API (replace this with your actual query in config.yaml)
SELECT refresh_token
FROM subscriptions
WHERE subscription_id = %(subscription_id)s
LIMIT 1;
