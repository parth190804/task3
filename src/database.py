import sqlite3
from datetime import datetime

DB_PATH = 'database/weather_system.db'

def create_tables():
    """Initializes the database with normalized tables."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Table 1: Master list of cities
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS cities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            city_name TEXT UNIQUE,
            country TEXT
        )''')
    
    # Table 2: The actual weather readings (linked to cities)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS weather_logs (
            log_id INTEGER PRIMARY KEY AUTOINCREMENT,
            city_name TEXT,
            temperature REAL,
            humidity INTEGER,
            description TEXT,
            wind_speed REAL,      
            timestamp DATETIME
        )''')
    
    conn.commit()
    conn.close()
    print("✅ Database initialized and tables created!")

def save_weather(data):
    """Saves the cleaned dictionary into the logs table."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    try:
        cursor.execute('''
            INSERT INTO weather_logs (city_name, temperature, humidity, description, wind_speed, timestamp)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (data['city'], data['temp'], data['humidity'], data['description'], data['wind_speed'], datetime.now()))
        conn.commit()
    except Exception as e:
        print(f"❌ Database Error: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    create_tables()