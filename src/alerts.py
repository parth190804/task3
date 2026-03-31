import winsound

def check_for_alerts(data):
    """
    Categorizes weather data into professional severity levels.
    """
    alerts = []
    temp = data['temp']
    description = data['description'].lower()

    # 1. CRITICAL (High Heat)
    if temp > 38:
        alerts.append(('CRITICAL', f"Extreme heat in {data['city']} ({temp}C)"))
    
    # 2. ADVISORY (Haze/Smoke/High Temp)
    elif temp > 32 or "haze" in description or "smoke" in description:
        alerts.append(('ADVISORY', f"Weather condition notice for {data['city']}"))

    # 3. NOTICE (Rain)
    if "rain" in description:
        alerts.append(('NOTICE', f"Rain detected in {data['city']}"))

    return alerts

def trigger_alert_sound():
    """Plays a 2-second system beep for critical alerts."""
    winsound.Beep(1000, 2000)