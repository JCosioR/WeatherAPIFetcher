class WeatherParser:
    @staticmethod
    def parse_temperature(data):
        try:
            return data['main']['temp']
        except KeyError:
            return None