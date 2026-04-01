import time
import sys
import logging
from datetime import datetime
from config.config import CITIES
from src.api_client import fetch_weather
from src.processor import transform_weather_data
from src.validators import is_valid_weather
# Import both save functions now
from src.database import save_weather, save_alert 
from src.alerts import check_for_alerts, trigger_alert_sound

# --- PROFESSIONAL LOGGING CONFIGURATION ---
logging.basicConfig(
    filename='logs/pipeline.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def run_weather_pipeline():
    print(f"\n--- ETL CYCLE STARTED: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ---")
    logging.info("Starting new ETL synchronization cycle.")
    
    success_count = 0
    
    for city in CITIES:
        raw_data = fetch_weather(city)
        
        if raw_data:
            clean_data = transform_weather_data(raw_data)
            
            if is_valid_weather(clean_data):
                # --- CHANGE 1: Capture the log_id when saving ---
                log_id = save_weather(clean_data)
                
                success_count += 1
                logging.info(f"Successfully synchronized: {city}")
                print(f"OK: {city} data saved to database.")

                # 5. ALERTING: Real-time analysis of fetched data
                active_alerts = check_for_alerts(clean_data)
                
                for severity, message in active_alerts:
                    alert_output = f"ALERT : {severity} : {message}"
                    
                    # --- CHANGE 2: Save the alert to the 3rd Table (weather_alerts) ---
                    save_alert(log_id, severity, message)
                    
                    if severity == 'CRITICAL':
                        print(f"!!! {alert_output} !!!")
                        logging.critical(alert_output)
                        trigger_alert_sound() 
                    else:
                        print(alert_output)
                        logging.info(alert_output)
            else:
                logging.warning(f"Validation failed for: {city}")
                print(f"Error: Validation failed for {city}.")
        else:
            logging.error(f"Network error or Invalid API response for: {city}")
            print(f"Error: Could not reach API for {city}.")

        time.sleep(1)

    print(f"--- ETL CYCLE COMPLETE: {success_count}/{len(CITIES)} cities processed ---")

def start_automation(interval_hours=1):
    seconds = int(interval_hours * 3600)
    print("=============================================")
    print("   WEATHER MONITORING SERVICE INITIALIZED    ")
    print(f"   Frequency: Every {interval_hours} hour(s)   ")
    print("=============================================")

    try:
        while True:
            run_weather_pipeline()
            print(f"\n[IDLE] System standby. Next update in {interval_hours} hour(s).")
            time.sleep(seconds)
            
    except KeyboardInterrupt:
        print("\n[SHUTDOWN] Automation stopped by user.")
        sys.exit(0)
    except Exception as e:
        logging.error(f"Unexpected System Crash: {str(e)}")
        print(f"FATAL ERROR: {e}")
        sys.exit(1)

if __name__ == "__main__":
    start_automation(interval_hours=1)