# analysis_agent.py

class AnalysisAgent:
    def analyze(self, weather_data, preferences):
        """Basic heuristic analysis"""
        if not weather_data.get("ok"):
            return {"score": 0, "reason": f"Weather unavailable: {weather_data.get('error')}"}

        raw = weather_data.get("raw", {})
        temp = raw.get("temperature") or raw.get("temp") or 25
        wind = raw.get("windspeed") or 10

        reasons = []
        score = 0

        pref = preferences.lower()

        if "beach" in pref:
            if 20 <= temp <= 35:
                score += 1
                reasons.append("Perfect temperature for a beach day.")
            else:
                reasons.append("Temperature not ideal for the beach.")
        if "hiking" in pref:
            if temp < 30 and wind < 20:
                score += 1
                reasons.append("Good weather for hiking.")
            else:
                reasons.append("Too hot or windy for hiking.")
        if "snow" in pref:
            if temp < 5:
                score += 1
                reasons.append("Cold enough for snow.")
            else:
                reasons.append("Unlikely to see snow.")

        if not reasons:
            reasons.append("Weather conditions seem moderate.")

        return {"score": score, "reason": " ".join(reasons)}
