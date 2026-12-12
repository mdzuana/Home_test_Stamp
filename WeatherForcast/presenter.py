"""Formats and displays daily weather forecast entries."""

from datetime import datetime, timedelta, timezone
from typing import List


class ForecastPresenter:
    """Selects one temperature per day (every 24h / 8 slots) and renders output."""

    def __init__(self, timezone_seconds: int) -> None:
        self.local_tz = timezone(timedelta(seconds=timezone_seconds))

    def format_date(self, timestamp: int) -> str:
        """Converts Unix timestamp into 'Day, DD Month YYYY' local format."""
        local_dt = datetime.fromtimestamp(timestamp, tz=self.local_tz)
        return local_dt.strftime("%a, %d %B %Y")

    def display(self, city: str, entries: List[dict], days: int = 5) -> None:
        """Prints one temperature per day for the requested number of days."""
        daily_entries = entries[::8][:days]
        if not daily_entries:
            raise RuntimeError("No forecast data available.")

        slot_hour = datetime.fromtimestamp(daily_entries[0]["dt"], tz=self.local_tz).strftime("%H:%M")
        print(f"{city} - {slot_hour} local time")

        for entry in daily_entries:
            date_label = self.format_date(entry["dt"])
            temp = entry["main"]["temp"]
            print(f"{date_label}: {temp:.1f} C")