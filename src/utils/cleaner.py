def clean_weather_data(raw_data, lat, lon, timestamp):
    return {
        "timestamp": timestamp,
        "latitude": lat,
        "longitude": lon,
        "hourly": raw_data.get("hourly", {})
    }
