import sqlite3
import os

def init_db():
    if not os.path.exists('database'):
        os.makedirs('database')
    
    conn = sqlite3.connect('database/weather_system.db')
    with open('database/schema.sql', 'r') as f:
        conn.executescript(f.read())
    conn.close()
    print("Database initialized successfully in /database folder.")

if __name__ == "__main__":
    init_db()