import sqlite3
from datetime import datetime
import os

# Ensure the database directory exists
os.makedirs('database', exist_ok=True)
DB_PATH = 'database/weather_system.db'

def create_tables():
    """Initializes the database with 3+ Normalized Tables."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Enable Foreign Key support in SQLite
    cursor.execute("PRAGMA foreign_keys = ON;")

    # Table 1: Master list of cities (Normalized: Static data)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS cities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            city_name TEXT UNIQUE,
            country TEXT
        )''')
    
    # Table 2: The actual weather readings (Linked to cities via city_id)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS weather_logs (
            log_id INTEGER PRIMARY KEY AUTOINCREMENT,
            city_id INTEGER,
            temperature REAL,
            humidity INTEGER,
            description TEXT,
            wind_speed REAL,      
            timestamp DATETIME,
            FOREIGN KEY (city_id) REFERENCES cities (id)
        )''')

    # Table 3: Alert History (Links to a specific log entry)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS weather_alerts (
            alert_id INTEGER PRIMARY KEY AUTOINCREMENT,
            log_id INTEGER,
            alert_type TEXT,
            message TEXT,
            FOREIGN KEY (log_id) REFERENCES weather_logs (log_id)
        )''')
    
    conn.commit()
    conn.close()
    print("✅ Database initialized with 3 Normalized Tables!")

def save_weather(data):
    """Saves weather data using relational linking (Normalization)."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    try:
        # 1. Ensure city exists in 'cities' table and get its unique ID
        cursor.execute('INSERT OR IGNORE INTO cities (city_name) VALUES (?)', (data['city'],))
        cursor.execute('SELECT id FROM cities WHERE city_name = ?', (data['city'],))
        city_id = cursor.fetchone()[0]

        # 2. Insert the weather log using that city_id (The 'Normalized' way)
        cursor.execute('''
            INSERT INTO weather_logs (city_id, temperature, humidity, description, wind_speed, timestamp)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (city_id, data['temp'], data['humidity'], data['description'], data['wind_speed'], data['timestamp']))
        
        # Get the ID of the log we just inserted (for potential alerts)
        log_id = cursor.lastrowid
        
        conn.commit()
        return log_id # Returning this so the Alert system can use it
    except Exception as e:
        print(f"❌ Database Error: {e}")
        return None
    finally:
        conn.close()

def save_alert(log_id, alert_type, message):
    """Saves a record to the 3rd table (weather_alerts)."""
    if log_id is None: return
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO weather_alerts (log_id, alert_type, message)
        VALUES (?, ?, ?)
    ''', (log_id, alert_type, message))
    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_tables()