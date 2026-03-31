import sqlite3

def get_db_connection():
    return sqlite3.connect('database/weather_system.db')

def run_deep_analytics():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    print("\n--- IN-DEPTH WEATHER INTELLIGENCE REPORT ---")
    
    # 1. Hottest City
    cursor.execute("SELECT city_name, temperature FROM weather_logs ORDER BY temperature DESC LIMIT 1")
    row = cursor.fetchone()
    print(f"1. Hottest City: {row[0]} at {row[1]}C")

    # 2. Coldest City
    cursor.execute("SELECT city_name, temperature FROM weather_logs ORDER BY temperature ASC LIMIT 1")
    row = cursor.fetchone()
    print(f"2. Coldest City: {row[0]} at {row[1]}C")

    # 3. Average Temperature (All Cities)
    cursor.execute("SELECT AVG(temperature) FROM weather_logs")
    avg_temp = cursor.fetchone()[0]
    print(f"3. Global Average Temperature: {round(avg_temp, 2)}C")

    # 4. Highest Humidity
    cursor.execute("SELECT city_name, humidity FROM weather_logs ORDER BY humidity DESC LIMIT 1")
    row = cursor.fetchone()
    print(f"4. Maximum Humidity: {row[0]} ({row[1]}%)")

    # 5. Lowest Humidity
    cursor.execute("SELECT city_name, humidity FROM weather_logs ORDER BY humidity ASC LIMIT 1")
    row = cursor.fetchone()
    print(f"5. Minimum Humidity: {row[0]} ({row[1]}%)")

    # 6. Breeziest City (Wind Speed)
    cursor.execute("SELECT city_name, wind_speed FROM weather_logs ORDER BY wind_speed DESC LIMIT 1")
    row = cursor.fetchone()
    print(f"6. Highest Wind Speed: {row[0]} ({row[1]} m/s)")

    # 7. High Humidity Warning Count (>80%)
    cursor.execute("SELECT COUNT(*) FROM weather_logs WHERE humidity > 80")
    count = cursor.fetchone()[0]
    print(f"7. Cities with Humidity > 80%: {count}")

    # 8. Pleasant Temperature Count (20C - 30C)
    cursor.execute("SELECT COUNT(*) FROM weather_logs WHERE temperature BETWEEN 20 AND 30")
    count = cursor.fetchone()[0]
    print(f"8. Cities with Pleasant Weather (20C-30C): {count}")

    # 9. Top 3 Hottest Cities (Ranking)
    print("\n9. Top 3 Hottest Cities Ranking:")
    cursor.execute("SELECT city_name, temperature FROM weather_logs ORDER BY temperature DESC LIMIT 3")
    for i, (city, temp) in enumerate(cursor.fetchall(), 1):
        print(f"   {i}. {city}: {temp}C")

    # 10. Weather Condition Distribution
    print("\n10. Weather Condition Summary:")
    cursor.execute("SELECT description, COUNT(*) FROM weather_logs GROUP BY description")
    for desc, count in cursor.fetchall():
        print(f"   - {desc.capitalize()}: {count} cities")

    # 11. Total Data Points
    cursor.execute("SELECT COUNT(*) FROM weather_logs")
    total = cursor.fetchone()[0]
    print(f"\n11. Total records in database: {total}")

    # 12. Most Recent Update Time
    cursor.execute("SELECT MAX(timestamp) FROM weather_logs")
    last_update = cursor.fetchone()[0]
    print(f"12. Last Database Sync: {last_update}")

    conn.close()

if __name__ == "__main__":
    run_deep_analytics()