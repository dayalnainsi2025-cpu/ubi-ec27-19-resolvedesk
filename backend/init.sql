
CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE IF NOT EXISTS policy_chunks (
    id SERIAL PRIMARY KEY,
    policy_id VARCHAR(100) NOT NULL,
    policy_name VARCHAR(255),
    section_title VARCHAR(255),
    chunk_text TEXT NOT NULL,
    embedding vector(768)
);
