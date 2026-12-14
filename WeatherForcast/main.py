import getpass
import json
import sys

import config
from client import WeatherClient
from presenter import ForecastPresenter


def get_api_key() -> str:
    """Uses config.OPENWEATHER if filled, otherwise prompts the user securely."""
    if config.KEY.strip():
        return config.KEY.strip()
    if not sys.stdin.isatty():
        raise RuntimeError("API key required. Fill OPENWEATHER in config.py or run interactively.")
    
    entered = getpass.getpass("OpenWeatherMap API key: ").strip()
    if not entered:
        raise RuntimeError("API key cannot be empty.")
    if not entered.isprintable():
        raise RuntimeError("Invalid characters detected (avoid Ctrl+V in CMD; use right-click to paste).")
    return entered


def main() -> int:
    try:
        client = WeatherClient(get_api_key())
        data = client.fetch_forecast(config.DEFAULT_LAT, config.DEFAULT_LON)

        presenter = ForecastPresenter(data["city"]["timezone"])
        presenter.display(data["city"]["name"], data["list"], config.FORECAST_DAYS)
        return 0
    except (KeyError, TypeError, json.JSONDecodeError):
        print("Invalid response format from weather provider.", file=sys.stderr)
    except RuntimeError as err:
        print(err, file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())