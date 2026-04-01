-- Table 1: Static City Information
CREATE TABLE IF NOT EXISTS locations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    city_name TEXT UNIQUE,
    country TEXT,
    lat REAL,
    lon REAL
);

-- Table 2: Historical Weather Data (Normalized)
CREATE TABLE IF NOT EXISTS weather_readings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    location_id INTEGER,
    temp REAL,
    humidity INTEGER,
    description TEXT,
    wind_speed REAL,
    timestamp DATETIME,
    FOREIGN KEY (location_id) REFERENCES locations (id)
);

-- Table 3: System Alerts
CREATE TABLE IF NOT EXISTS weather_alerts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    reading_id INTEGER,
    alert_type TEXT,
    alert_message TEXT,
    FOREIGN KEY (reading_id) REFERENCES weather_readings (id)
);