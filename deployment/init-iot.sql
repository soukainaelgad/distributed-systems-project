CREATE TABLE IF NOT EXISTS measurements (
    id SERIAL PRIMARY KEY,
    gateway_id VARCHAR(10) NOT NULL,
    measured_at TIMESTAMP NOT NULL,
    soil_humidity DOUBLE PRECISION,
    temperature DOUBLE PRECISION,
    air_humidity DOUBLE PRECISION,
    mongo_id VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS alerts (
    id SERIAL PRIMARY KEY,
    gateway_id VARCHAR(10) NOT NULL,
    alert_type VARCHAR(50) NOT NULL,
    value DOUBLE PRECISION,
    threshold DOUBLE PRECISION,
    message TEXT,
    created_at TIMESTAMP NOT NULL
);