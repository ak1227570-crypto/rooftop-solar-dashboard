import json
import os
from datetime import datetime
import requests

# Bahawalpur coordinates with automatic local timezone
url = "https://api.open-meteo.com/v1/forecast?latitude=29.3956&longitude=71.6836&hourly=temperature_2m,cloud_cover,shortwave_radiation&timezone=auto&forecast_days=1"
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

# Get current local hour (0 to 23)
current_hour = datetime.now().hour
start_hour = max(0, current_hour - 5)

# Extract the previous 5 hours of data
times = data["hourly"]["time"][start_hour:current_hour]
temps = data["hourly"]["temperature_2m"][start_hour:current_hour]
sunlight = data["hourly"]["shortwave_radiation"][start_hour:current_hour]
# Convert 24-hour format to 12-hour AM/PM format
formatted_times = [datetime.strptime(t, "%Y-%m-%dT%H:%M").strftime("%I:%M %p") for t in times]

print(f"\nData Source: {source}")
print("Previous 5 Hours Timestamps:", formatted_times)
print("Previous 5 Hours Temperature (°C):", temps)
print("Previous 5 Hours Sunlight (W/m²):", sunlight)