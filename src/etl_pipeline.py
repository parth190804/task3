import time
import sys
import logging
from datetime import datetime
from config.config import CITIES
from src.api_client import fetch_weather
from src.processor import transform_weather_data
from src.validators import is_valid_weather
from src.database import save_weather
from src.alerts import check_for_alerts, trigger_alert_sound

# --- PROFESSIONAL LOGGING CONFIGURATION ---
logging.basicConfig(
    filename='logs/pipeline.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def run_weather_pipeline():
    """
    Executes a single ETL cycle for all configured cities.
    """
    print(f"\n--- ETL CYCLE STARTED: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ---")
    logging.info("Starting new ETL synchronization cycle.")
    
    success_count = 0
    
    for city in CITIES:
        # 1. EXTRACT: Fetch from OpenWeatherMap API
        raw_data = fetch_weather(city)
        
        if raw_data:
            # 2. TRANSFORM: Clean and structure the raw JSON
            clean_data = transform_weather_data(raw_data)
            
            # 3. VALIDATE: Ensure data quality
            if is_valid_weather(clean_data):
                
                # 4. LOAD: Persist to SQLite Database
                save_weather(clean_data)
                success_count += 1
                logging.info(f"Successfully synchronized: {city}")
                print(f"OK: {city} data saved to database.")

                # 5. ALERTING: Real-time analysis of fetched data
                active_alerts = check_for_alerts(clean_data)
                
                for severity, message in active_alerts:
                    # The professional format you requested
                    alert_output = f"ALERT : {severity} : {message}"
                    
                    if severity == 'CRITICAL':
                        print(f"!!! {alert_output} !!!")
                        logging.critical(alert_output)
                        # Only beep for Critical Heat
                        trigger_alert_sound() 
                    else:
                        # Log and print Advisory/Notice without beeping
                        print(alert_output)
                        logging.info(alert_output)
            else:
                logging.warning(f"Validation failed for: {city}")
                print(f"Error: Validation failed for {city}.")
        else:
            logging.error(f"Network error or Invalid API response for: {city}")
            print(f"Error: Could not reach API for {city}.")

        # Respect API Rate Limits (1 second pause between cities)
        time.sleep(1)

    print(f"--- ETL CYCLE COMPLETE: {success_count}/{len(CITIES)} cities processed ---")
    logging.info(f"Cycle finished. Successfully processed {success_count} cities.")

def start_automation(interval_hours=1):
    """
    Main entry point: Runs the weather service in a continuous loop.
    """
    seconds = int(interval_hours * 3600)
    
    print("=============================================")
    print("   WEATHER MONITORING SERVICE INITIALIZED    ")
    print(f"   Frequency: Every {interval_hours} hour(s)   ")
    print("   Press Ctrl+C to safely terminate service  ")
    print("=============================================")

    try:
        while True:
            run_weather_pipeline()
            
            print(f"\n[IDLE] System standby. Next update in {interval_hours} hour(s).")
            # The system waits here until the next scheduled run
            time.sleep(seconds)
            
    except KeyboardInterrupt:
        print("\n[SHUTDOWN] Automation stopped by user. Cleaning up resources...")
        sys.exit(0)
    except Exception as e:
        logging.error(f"Unexpected System Crash: {str(e)}")
        print(f"FATAL ERROR: {e}")
        sys.exit(1)

if __name__ == "__main__":
    # Start the automated service (Default: 1 Hour)
    start_automation(interval_hours=1)