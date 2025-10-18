# config.py

import os

# Weather.com API details (leave blank to use Open-Meteo fallback)
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY", "")
WEATHER_API_ENDPOINT = os.getenv(
    "WEATHER_API_ENDPOINT",
    "https://api.weather.com/v3/wx/conditions/current"
)

# Hugging Face model (free text-to-text)
HF_MODEL_NAME = os.getenv("HF_MODEL_NAME", "google/flan-t5-small")

# Short-term memory size
SHORT_TERM_MEMORY_LIMIT = 5
