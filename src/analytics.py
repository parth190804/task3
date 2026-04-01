import sqlite3
import time
import pandas as pd
from src.database import DB_PATH

def run_12_project_queries():
    conn = sqlite3.connect(DB_PATH)
    print("\n" + "="*60)
    print("       OFFICIAL TASK 3: 12-POINT ANALYTICS REPORT")
    print("="*60)

    # 1. Total records collected across all domains
    print("\n[1] TOTAL DATA SAMPLES COLLECTED:")
    print(pd.read_sql_query("SELECT COUNT(*) as total_records FROM weather_logs", conn))

    # 2. Average Temperature by City (Normalization Check)
    print("\n[2] AVG TEMP BY LOCATION (JOIN cities + logs):")
    print(pd.read_sql_query("""
        SELECT c.city_name, AVG(w.temperature) as avg_temp 
        FROM weather_logs w 
        JOIN cities c ON w.city_id = c.id 
        GROUP BY c.city_name""", conn))

    # 3. Maximum Humidity recorded in the cycle
    print("\n[3] MAXIMUM HUMIDITY IDENTIFIED:")
    print(pd.read_sql_query("SELECT MAX(humidity) as max_humidity FROM weather_logs", conn))

    # 4. Identification of "Extreme Heat" cities (>30°C)
    print("\n[4] CITIES EXPERIENCING EXTREME HEAT (>30°C):")
    print(pd.read_sql_query("""
        SELECT DISTINCT c.city_name, w.temperature 
        FROM weather_logs w 
        JOIN cities c ON w.city_id = c.id 
        WHERE w.temperature > 30""", conn))

    # 5. Summary of Alerts by Severity (Table 3 Check)
    print("\n[5] SYSTEM ALERT SUMMARY (Table 3):")
    print(pd.read_sql_query("SELECT alert_type, COUNT(*) as count FROM weather_alerts GROUP BY alert_type", conn))

    # 6. Cities with active Rain/Storm descriptions
    print("\n[6] PRECIPITATION WATCH (Rain/Drizzle/Storm):")
    print(pd.read_sql_query("""
        SELECT DISTINCT c.city_name, w.description 
        FROM weather_logs w 
        JOIN cities c ON w.city_id = c.id 
        WHERE w.description LIKE '%rain%' OR w.description LIKE '%drizzle%'""", conn))

    # 7. Minimum Temperature recorded
    print("\n[7] LOWEST TEMPERATURE RECORDED:")
    print(pd.read_sql_query("SELECT MIN(temperature) as min_temp FROM weather_logs", conn))

    # 8. List of all "Critical" alerts for high-priority monitoring
    print("\n[8] CRITICAL EVENT LOG:")
    print(pd.read_sql_query("""
        SELECT c.city_name, a.message 
        FROM weather_alerts a 
        JOIN weather_logs w ON a.log_id = w.log_id 
        JOIN cities c ON w.city_id = c.id 
        WHERE a.alert_type = 'CRITICAL'""", conn))

    # 9. Wind speed analysis for high-wind cities (>5 m/s)
    print("\n[9] HIGH WIND ANALYSIS (>5 m/s):")
    print(pd.read_sql_query("""
        SELECT c.city_name, w.wind_speed 
        FROM weather_logs w 
        JOIN cities c ON w.city_id = c.id 
        WHERE w.wind_speed > 5""", conn))

    # 10. Most recent 5 updates (System heartbeat)
    print("\n[10] RECENT SYSTEM HEARTBEAT (Last 5 Updates):")
    print(pd.read_sql_query("""
        SELECT c.city_name, w.timestamp 
        FROM weather_logs w 
        JOIN cities c ON w.city_id = c.id 
        ORDER BY w.timestamp DESC LIMIT 5""", conn))

    # 11. Average Humidity
    print("\n" + "-"*30)
    print("[11] GLOBAL AVERAGE HUMIDITY:")
    df11 = pd.read_sql_query("SELECT AVG(humidity) as global_avg_humidity FROM weather_logs", conn)
    print(df11.to_string(index=False)) # to_string removes the '0' index glitch
    print("-"*30, flush=True)

    # Small pause to prevent terminal overlap
    time.sleep(0.1)

    # 12. Full Relational Audit
    print("\n" + "-"*30)
    print("[12] FULL RELATIONAL DATA AUDIT (JOINING 3 TABLES):")
    query12 = """
        SELECT c.city_name, w.temperature, a.alert_type 
        FROM cities c 
        JOIN weather_logs w ON c.id = w.city_id 
        LEFT JOIN weather_alerts a ON w.log_id = a.log_id 
        LIMIT 10
    """
    df12 = pd.read_sql_query(query12, conn)
    print(df12.to_string(index=False))
    print("-"*30, flush=True)

    conn.close()

if __name__ == "__main__":
    run_12_project_queries()