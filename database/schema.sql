CREATE TABLE IF NOT EXISTS weather_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    city_name TEXT,
    temperature REAL,
    humidity INTEGER,
    description TEXT,
    wind_speed REAL,
    timestamp DATETIME
);