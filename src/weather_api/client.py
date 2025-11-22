import requests

class WeatherAPIClient:
    def __init__(self, api_key: str, base_url: str):
        self.api_key = api_key
        self.base_url = base_url

    def fetch_weather(self, location: str):
        params = {'q': location, 'appid': self.api_key}
        response = requests.get(self.base_url, params= params)
        response.raise_for_status()
        return response.json()