import requests
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv('WEATHER_API_KEY')

if not api_key:
    raise SystemExit(
        "Missing WEATHER_API_KEY. Put it in a .env file:\nWEATHER_API_KEY=your_key_here")

Emojis = {
"Thunderstorm": "⛈️",
    "Drizzle": "🌦️",
    "Rain": "🌧️",
    "Snow": "❄️",
    "Mist": "🌫️",
    "Smoke": "🌫️",
    "Haze": "🌫️",
    "Dust": "🌫️",
    "Fog": "🌫️",
    "Sand": "🌫️",
    "Ash": "🌫️",
    "Squall": "🌬️",
    "Tornado": "🌪️",
    "Clear": "☀️",
    "Clouds": "☁️",
}

city = input("Enter city: ").strip()
if not city:
    print("City not found")
    raise SystemExit()

units_in = input("Units? (C for Celsius / F for Fahrenheit): ").strip().lower()
if units_in.startswith("f"):
    units, temp_symbol, wind_symbol = "imperial", "°F", "mph"
elif units_in.startswith("c"):
    units, temp_symbol, wind_symbol = "metric", "°C", "m/s"
else:
    print("Invalid input. Defaulting to Celsius..")
    units, temp_symbol, wind_symbol = "metric", "°C", "m/s"




url = "https://api.openweathermap.org/data/2.5/weather"
params = {"q": city, "appid": api_key, "units": units}


try:
    r = requests.get(url, params=params, timeout=10)
    r.raise_for_status()
    data = r.json()
except requests.RequestException as e:
    print("Network error:", e)
    raise SystemExit()


cod = int(data.get("cod", 0))
if cod != 200:
    print(f"Error ({cod}): {data.get('message', 'Unknown error')}")
    raise SystemExit()



name = data["name"]
weather_main = data["weather"][0]["main"]
icon = Emojis.get(weather_main, "")
description = data["weather"][0]["description"]
temp = round(data["main"]["temp"])
feels_like = round(data["main"]["feels_like"])
hum = data["main"]["humidity"]
wind_speed = data["wind"]["speed"]

print()
print(f"{icon} Weather in {name}")
print(f"Current temperature is {temp}{temp_symbol} (Feels like {feels_like}{temp_symbol})")
print(f"Condition: {description}")
print(f"Wind speed: {wind_speed} {wind_symbol}")
print(f"Humidity: {hum}%")




