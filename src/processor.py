import datetime


def transform_weather_data(raw_data):
    temp_raw = raw_data['main']['temp']
    
    # SMART CONVERSION: 
    # If the number is > 200, it's definitely Kelvin. Convert it.
    # If the number is < 100, the API probably already sent Celsius.
    if temp_raw > 100:
        temp_celsius = round(temp_raw - 273.15, 2)
    else:
        temp_celsius = round(temp_raw, 2)

    clean_data = {
        'city': raw_data.get('name'),
        'temp': temp_celsius,
        'humidity': raw_data['main'].get('humidity'),
        'description': raw_data['weather'][0].get('description'),
        'wind_speed': raw_data['wind'].get('speed'),
        'timestamp': datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }
    return clean_data