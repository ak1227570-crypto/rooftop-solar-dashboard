import pandas as pd
import numpy as np
import random

np.random.seed(42)
random.seed(42)

rows = 315
dates = pd.date_range(start="2026-01-01", periods=rows, freq="h")

data = []
for i in range(rows):
    # Deliberately add invalid meter IDs for Regex testing later
    if i % 25 == 0:
        meter_id = f"INVALID_{i}"
    else:
        meter_id = f"BWP-MTR-{random.randint(1001, 1005)}"

    # Deliberately add missing values (NaN) and abnormal spikes
    if i % 18 == 0:
        kwh = np.nan
    elif i % 40 == 0:
        kwh = 999.9  # Abnormal sensor spike
    else:
        kwh = round(random.uniform(0.5, 4.5), 2)

    data.append([dates[i].strftime("%Y-%m-%d %H:%M:%S"), meter_id, kwh])

df = pd.DataFrame(data, columns=["Timestamp", "Meter_ID", "Consumption_kWh"])

# Add 5 duplicate rows to test duplicate cleaning later
df = pd.concat([df, df.iloc[:5]], ignore_index=True)

df.to_csv("household_consumption_messy.csv", index=False)
print("Successfully generated 'household_consumption_messy.csv' with", len(df), "rows.")