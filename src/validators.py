def is_valid_weather(data):
    """
    Returns True if the weather data is realistic and complete.
    Returns False if something looks wrong.
    """
    if not data:
        return False

    # 1. Check for realistic temperature (Celsius)
    # If it's 200°C or -100°C, something is wrong with the API/Sensor
    if not (-60 <= data['temp'] <= 60):
        print(f"⚠️ Validation Failed: Unrealistic temperature ({data['temp']}°C)")
        return False

    # 2. Check Humidity (Must be between 0 and 100%)
    if not (0 <= data['humidity'] <= 100):
        print(f"⚠️ Validation Failed: Invalid humidity ({data['humidity']}%)")
        return False

    # 3. Check if we actually got a description
    if not data['description'] or len(data['description']) < 3:
        return False

    return True