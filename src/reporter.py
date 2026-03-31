import sqlite3

def check_saved_data():
    conn = sqlite3.connect('database/weather_system.db')
    cursor = conn.cursor()
    
    # This selects everything from your weather_logs table
    cursor.execute("SELECT * FROM weather_logs")
    rows = cursor.fetchall()
    
    print(f"\n📊 Database Report: Found {len(rows)} entries.")
    print("-" * 50)
    for row in rows:
        print(f"ID: {row[0]} | City: {row[1]} | Temp: {row[2]}°C | Desc: {row[4]} | Time: {row[5]}")
    
    conn.close()

if __name__ == "__main__":
    check_saved_data()