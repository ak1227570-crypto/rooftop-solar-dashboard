import json
import os
import requests

# Bahawalpur coordinates (Latitude and Longitude)
url = "https://api.open-meteo.com/v1/forecast?latitude=29.3956&longitude=71.6836&hourly=temperature_2m,cloud_cover,shortwave_radiation&forecast_days=1"
cache_file = "solar_cache.json"

try:
    print("Fetching live solar data for Bahawalpur...")
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    data = response.json()

    # Save live API data to a local JSON file for offline backup
    with open(cache_file, "w") as f:
        json.dump(data, f, indent=4)
    source = "Live API (Online)"

except Exception as e:
    print("Network unavailable or API error. Loading from offline cache...")
    if os.path.exists(cache_file):
        with open(cache_file, "r") as f:
            data = json.load(f)
        source = "Offline Cache (Local JSON)"
    else:
        print("Error: No offline backup file found. Please connect to the internet and run once.")
        exit()

temps = data["hourly"]["temperature_2m"][:5]
sunlight = data["hourly"]["shortwave_radiation"][:5]

print(f"\nData Source: {source}")
print("First 5 Hours Temperature (°C):", temps)
print("First 5 Hours Sunlight (W/m²):", sunlight)