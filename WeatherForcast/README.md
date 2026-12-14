# Jakarta Weather Forecast CLI

A small Python command-line application that requests the OpenWeatherMap
5-day / 3-hour forecast and prints one temperature for every 24-hour interval
for Jakarta.

## What the Program Does

1. Reads the OpenWeatherMap API key from `config.KEY`.
2. If `config.KEY` is empty, prompts for the key with hidden terminal input.
3. Sends one HTTP request using Jakarta coordinates:
   latitude `-6.2088` and longitude `106.8456`.
4. Reads the `city.timezone` offset returned by OpenWeatherMap.
5. Selects every eighth forecast entry and formats up to five entries for
   terminal output.

Example output:

```text
Jakarta - 13:00 local time
Sat, 12 December 2026: 31.2 C
Sun, 13 December 2026: 30.8 C
Mon, 14 December 2026: 29.5 C
Tue, 15 December 2026: 30.1 C
Wed, 16 December 2026: 31.0 C
```

The date and temperature values in the example are illustrative.

## Selection Algorithm

The forecast provider normally returns entries in chronological order at
approximately 3-hour intervals. The program uses stride slicing:

```python
daily_entries = entries[::8][:days]
```

This selects indexes `0, 8, 16, 24, 32, ...` and limits the result to
`FORECAST_DAYS`, which is currently `5`.

Because eight entries represent approximately 24 hours, each selected entry
is one 24-hour step from the previous selected entry. This is a simple
sampling method, not a weather prediction algorithm. The program does not
calculate averages or create forecast values; it prints temperatures returned
by OpenWeatherMap.

This method assumes forecast entries are present and evenly spaced. Missing
entries or a forecast window that starts partway through a local day can make
the selected entries represent different calendar days or skip a day.

## Project Files

| File | Purpose |
| --- | --- |
| `main.py` | Program entry point, API-key resolution, and error handling |
| `client.py` | Builds the API request and communicates with OpenWeatherMap |
| `presenter.py` | Converts timestamps, selects daily entries, and prints output |
| `config.py` | API endpoint, Jakarta coordinates, key, timeout, and forecast count |

## Requirements

- Python 3.8 or newer
- Internet access
- An active OpenWeatherMap API key

The application uses only the Python standard library.

## Setup

1. Create an account and API key at
   <https://openweathermap.org/>.
2. Open `config.py`.
3. Set `KEY` to your key:

```python
KEY = "your_api_key_here"
```

Alternatively, leave `KEY = ""` and run in an interactive terminal:

```text
python main.py
```

The program will then request the key through hidden `getpass` input.
Do not leave a real API key in `config.py` if the source code is shared or
committed.

## Run

From this project folder:

```text
python main.py
```

## Example Output

![Jakarta Weather Forecast CLI output](<Screenshot 2026-12-12 152830.png>)

## Customize the Location

The forecast location can be changed by editing `DEFAULT_LAT` and `DEFAULT_LON`
in `config.py`:

```python
DEFAULT_LAT = -6.2088
DEFAULT_LON = 106.8456
```

To find coordinates for another city:

1. Open the
   [OpenWeatherMap Geocoding API documentation](https://openweathermap.org/api/geocoding-api).
2. Use a geocoding endpoint or a location lookup service to find the city's
   latitude and longitude.
3. Copy the `lat` value to `DEFAULT_LAT`.
4. Copy the `lon` value to `DEFAULT_LON`.
5. Run `python main.py` again.

Example format:

```python
# Example: coordinates for the selected location
DEFAULT_LAT = -6.2088
DEFAULT_LON = 106.8456
```

The `lat` and `lon` values must be numeric and can be decimal values. The
application does not currently accept location coordinates as command-line
arguments.

## Key Configuration Behavior

`get_api_key()` uses `config.KEY` first. If the key is empty, it requires an
interactive terminal and prompts securely. In a non-interactive environment,
the program reports that an API key is required instead of hanging.

The key is sent to OpenWeatherMap as the `appid` URL parameter and is not
written to a file by this application.

## Error Handling

The program handles:

- Invalid API keys
- OpenWeatherMap HTTP errors
- Network and timeout failures
- Invalid or incomplete JSON responses
- Missing forecast entries

It prints errors to standard error and exits with status code `1` on failure.
