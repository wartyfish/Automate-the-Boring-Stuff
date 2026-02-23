## Setup

#1. Create a free OpenWeather account
#2. Export your API key:
#   export OPENWEATHER_API_KEY=your_key_here
#3. Run the script

import requests, os

API_KEY = os.getenv("OPENWEATHER_API_KEY")

# Manchester coordinates
lat = 53.4794892
lon = -2.2451148

url = "https://api.openweathermap.org/data/2.5/forecast"

params = {
    "lat":      lat,
    "lon":      lon,
    "appid":    API_KEY,
    "units":    "metric"
}

response = requests.get(url, params=params)
data = response.json()

LOW_VIS_THRESHOLD = 2000 #meters
print(API_KEY)
for forecast in data["list"]:
    weather = forecast["weather"][0]
    weather_id = weather["id"]
    visibility = forecast.get("visibility", 10000)
    time = forecast["dt_txt"]

    atmosphere_condition = 700 <= weather_id < 800  # Atmosphere codes 7xx = low vis
    low_visibility = visibility < LOW_VIS_THRESHOLD

    if atmosphere_condition or low_visibility:
        print("Lov visibility expected:")
        print(f"    Time: {time}")
        print(f"    Condition: {weather['description']}")
        print(f"    Visibility: {visibility} m\n")

    