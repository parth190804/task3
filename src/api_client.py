import requests
from config.config import API_KEY, BASE_URL
from src.processor import transform_weather_data
from src.database import save_weather
from src.validators import is_valid_weather

def fetch_weather(city_name):
    params = {
        'q': city_name,
        'appid': API_KEY,
        'units': 'metric'
    }
    
    try:
        response = requests.get(BASE_URL, params=params)
        
        # If the key is wrong or not active, this will tell us
        if response.status_code == 401:
            print(f"❌ API Key error for {city_name}. Check your .env file.")
            return None
            
        response.raise_for_status()
        return response.json()

    except Exception as e:
        print(f"❌ Could not connect for {city_name}: {e}")
        return None

if __name__ == "__main__":
    user_city = input("🏙️ Enter the city name you want to check: ")
    raw_data = fetch_weather(user_city)
    
    if raw_data:
        clean_data = transform_weather_data(raw_data)
        
        # --- THE NEW VALIDATION STEP ---
        if is_valid_weather(clean_data):
            print("\n--- 🌤️ Current Weather Snapshot ---")
            print(f"📍 City: {clean_data['city']}")
            print(f"🌡️ Temperature: {clean_data['temp']}°C")
            
            save_weather(clean_data)
            print("💾 Data validated and saved successfully!")
        else:
            print("❌ Data failed validation and was NOT saved.")
        