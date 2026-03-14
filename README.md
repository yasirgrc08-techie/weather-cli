# Weather CLI 🌤️

A lightweight command-line weather application built in Python. Fetches real-time weather data for any city worldwide.

## Features

- 🌡️ Current temperature, humidity, wind, UV index
- 📅 3-day weather forecast
- 🌍 Works for any city globally
- 📊 JSON output support for scripting
- 🚀 Zero dependencies — uses only Python standard library

## Installation

```bash
git clone https://github.com/yasirgrc08-techie/weather-cli.git
cd weather-cli
```

No pip install needed — pure Python 3!

## Usage

```bash
# Current weather
python weather.py London

# With 3-day forecast
python weather.py "New York" --forecast

# JSON output (for piping/scripting)
python weather.py Tokyo --json
```

## Example Output

```
==================================================
  Weather Report: London
==================================================
  Condition   : Partly cloudy
  Temperature : 15°C / 59°F
  Feels Like  : 14°C
  Humidity    : 72%
  Wind        : 13 km/h SW
  Visibility  : 10 km
  Pressure    : 1018 hPa
  UV Index    : 3
==================================================
```

## Tech Stack

- Python 3
- wttr.in API
- argparse for CLI interface

## License

MIT License
