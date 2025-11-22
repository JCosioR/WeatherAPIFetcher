import requests
from src.utils.cleaner import clean_weather_data
from src.utils.time_utils import current_timestamp_iso

API_URL = 'https://api.open-meteo.com/v1/forecast'

def fetcher_weather(coordinates, hourly_vars, timezone):
    timestamp = current_timestamp_iso()
    results = []

    for lat, lon in coordinates:
        params = {
            'latitude': lat,
            'longitude': lon,
            'hourly': ','.join(hourly_vars),
            'timezone': timezone,
        }

        try:
            response = requests.get(API_URL, params=params)
            response.raise_for_status()
            raw_data = response.json()

            cleaned = clean_weather_data(raw_data, lat, lon, timestamp)
            results.append(cleaned)

        except Exception as e:
            results.append({
                'timestamp': timestamp,
                'latitude': lat,
                'longitude': lon,
                'error': str(e),
            })

    return results
