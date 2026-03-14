#!/usr/bin/env python3
"""
Weather CLI - A command-line weather application
Fetches real-time weather data for any city using the wttr.in API.
Author: Yasir Sharfi
"""

import argparse
import json
import sys
import urllib.request
import urllib.error


def get_weather(city: str, units: str = "metric") -> dict:
    """Fetch weather data for a given city."""
    url = f"https://wttr.in/{urllib.request.quote(city)}?format=j1"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "WeatherCLI/1.0"})
        with urllib.request.urlopen(req, timeout=10) as response:
            return json.loads(response.read().decode())
    except urllib.error.URLError as e:
        print(f"Error: Could not fetch weather data - {e}")
        sys.exit(1)


def display_weather(data: dict, city: str):
    """Display formatted weather information."""
    current = data.get("current_condition", [{}])[0]
    
    temp_c = current.get("temp_C", "N/A")
    temp_f = current.get("temp_F", "N/A")
    humidity = current.get("humidity", "N/A")
    wind_speed = current.get("windspeedKmph", "N/A")
    wind_dir = current.get("winddir16Point", "N/A")
    feels_like = current.get("FeelsLikeC", "N/A")
    description = current.get("weatherDesc", [{}])[0].get("value", "N/A")
    visibility = current.get("visibility", "N/A")
    pressure = current.get("pressure", "N/A")
    uv_index = current.get("uvIndex", "N/A")

    print(f"\n{'='*50}")
    print(f"  Weather Report: {city.title()}")
    print(f"{'='*50}")
    print(f"  Condition   : {description}")
    print(f"  Temperature : {temp_c}°C / {temp_f}°F")
    print(f"  Feels Like  : {feels_like}°C")
    print(f"  Humidity    : {humidity}%")
    print(f"  Wind        : {wind_speed} km/h {wind_dir}")
    print(f"  Visibility  : {visibility} km")
    print(f"  Pressure    : {pressure} hPa")
    print(f"  UV Index    : {uv_index}")
    print(f"{'='*50}\n")


def display_forecast(data: dict, city: str):
    """Display 3-day forecast."""
    weather_list = data.get("weather", [])
    
    print(f"\n{'='*60}")
    print(f"  3-Day Forecast: {city.title()}")
    print(f"{'='*60}")
    print(f"  {'Date':<14} {'Min°C':<8} {'Max°C':<8} {'Condition'}")
    print(f"  {'-'*54}")
    
    for day in weather_list[:3]:
        date = day.get("date", "N/A")
        min_temp = day.get("mintempC", "N/A")
        max_temp = day.get("maxtempC", "N/A")
        desc = day.get("hourly", [{}])[4].get("weatherDesc", [{}])[0].get("value", "N/A")
        print(f"  {date:<14} {min_temp:<8} {max_temp:<8} {desc}")
    
    print(f"{'='*60}\n")


def main():
    parser = argparse.ArgumentParser(
        description="Weather CLI - Get weather info for any city",
        epilog="Example: python weather.py London --forecast"
    )
    parser.add_argument("city", help="City name to get weather for")
    parser.add_argument("-f", "--forecast", action="store_true",
                        help="Show 3-day forecast")
    parser.add_argument("-j", "--json", action="store_true",
                        help="Output raw JSON data")
    
    args = parser.parse_args()
    data = get_weather(args.city)
    
    if args.json:
        print(json.dumps(data, indent=2))
    else:
        display_weather(data, args.city)
        if args.forecast:
            display_forecast(data, args.city)


if __name__ == "__main__":
    main()
