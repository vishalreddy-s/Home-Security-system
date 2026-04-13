import time
import random
from engine import process_events

def generate_event():

    return {
        "time": time.strftime("%H:%M:%S"),
        "event": random.choice(["door_open", "motion", "none"]),
        "occupancy": random.choice(["home", "empty"]),
        "signal": random.choice(["active", "lost"])
    }


print("🔴 SMART HOME SECURITY SYSTEM STARTED...\n")

import pandas as pd
from engine import process_events

print("📊 Running Smart Home Security System with Dataset...\n")

# Load dataset
df = pd.read_csv("data/dataset.csv")

# Convert dataset row → event format
def convert_row_to_event(row):
    return {
        "time": row["timestamp"][11:16],   # extract HH:MM

        "event": row["anomaly_type"] if row["anomaly_type"] != "None" else "none",

        "occupancy": "empty" if row["target"] == "Intrusion" else "home",

        "signal": "active",

        "dataset_risk": row["target"]   
    }
# Process each row
for _, row in df.iterrows():
    event = convert_row_to_event(row)
    process_events([event])
    time.sleep(10)