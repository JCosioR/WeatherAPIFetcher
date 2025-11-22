from pathlib import Path
import json

from src.api_fetcher.api_fetcher import fetcher_weather
from src.utils.time_utils import current_timestamp_filename

DATA_DIR = Path(__file__).resolve().parent.parent.parent / 'data'
DATA_DIR.mkdir(exist_ok=True)

coordinates = [
    [31.896552104816127, -116.57670599779725],
    [27.056729242041065, -109.4615277737563]
]

hourly_vars = ['temperature_2m', 'relative_humidity_2m']

def run_weather_fetcher():
    timestamp = current_timestamp_filename()
    filename = DATA_DIR / f'weather_{timestamp}.json'

    results = fetcher_weather(coordinates, hourly_vars, 'America/Los_Angeles')

    with filename.open('w') as f:
        json.dump(results, f, indent=4)

    print(f'Archivo guardado: {filename}')

# No se ejecuta automáticamente
# Eso lo hace main.py
