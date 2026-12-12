import json
import socket
import urllib.error
import urllib.parse
import urllib.request

import config


class WeatherClient:
    """Encapsulates API communication and provider error mapping."""

    def __init__(self, api_key: str, timeout: int = config.HTTP_TIMEOUT_SECONDS) -> None:
        self.api_key = api_key
        self.timeout = timeout

    def fetch_forecast(self, lat: float, lon: float) -> dict:
        """Fetches 5-day/3-hour forecast JSON for the given coordinates."""
        query = urllib.parse.urlencode(
            {"lat": lat, "lon": lon, "appid": self.api_key, "units": "metric"}
        )
        url = f"{config.OPENWEATHER_ENDPOINT}?{query}"

        try:
            with urllib.request.urlopen(url, timeout=self.timeout) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as err:
            if err.code == 401:
                raise RuntimeError("Invalid API key.") from None
            raise RuntimeError(f"OpenWeatherMap HTTP error: {err.code}") from None
        except (urllib.error.URLError, TimeoutError, socket.timeout):
            raise RuntimeError("Network error or request timed out.") from None