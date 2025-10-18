# weather_agent.py
import os, requests
from typing import Dict, Any, Optional, Tuple
from config import WEATHER_API_KEY, WEATHER_API_ENDPOINT

NOMINATIM_URL = "https://nominatim.openstreetmap.org/search"

class WeatherAgent:
    def geocode(self, place: str) -> Optional[Tuple[float, float]]:
        """Geocode a place to latitude & longitude."""
        try:
            params = {"q": place, "format": "json", "limit": 1}
            r = requests.get(NOMINATIM_URL, params=params, headers={"User-Agent": "travel-bot"})
            data = r.json()
            if data:
                return float(data[0]["lat"]), float(data[0]["lon"])
        except:
            return None

    def fetch_weather_com(self, place: str) -> Dict[str, Any]:
        """Weather.com API"""
        if not WEATHER_API_KEY:
            return {"ok": False, "error": "No WEATHER_API_KEY provided."}
        coords = self.geocode(place)
        if not coords:
            return {"ok": False, "error": "Could not geocode place."}
        lat, lon = coords
        try:
            params = {"apiKey": WEATHER_API_KEY, "format": "json", "language": "en-US", "geocode": f"{lat},{lon}"}
            r = requests.get(WEATHER_API_ENDPOINT, params=params, timeout=10)
            return {"ok": True, "raw": r.json()}
        except Exception as e:
            return {"ok": False, "error": str(e)}

    def fetch_open_meteo(self, place: str) -> Dict[str, Any]:
        """Fallback: Open-Meteo API"""
        coords = self.geocode(place)
        if not coords:
            return {"ok": False, "error": "Could not geocode place."}
        lat, lon = coords
        try:
            url = "https://api.open-meteo.com/v1/forecast"
            params = {"latitude": lat, "longitude": lon, "current_weather": "true"}
            r = requests.get(url, params=params, timeout=10)
            cw = r.json().get("current_weather", {})
            return {"ok": True, "raw": cw}
        except Exception as e:
            return {"ok": False, "error": str(e)}

    def get_weather(self, place: str, date: str) -> Dict[str, Any]:
        """Main method: fetch weather data"""
        if WEATHER_API_KEY:
            res = self.fetch_weather_com(place)
            if res["ok"]:
                return res
        return self.fetch_open_meteo(place)
