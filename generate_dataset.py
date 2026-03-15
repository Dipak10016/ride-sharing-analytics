"""
generate_dataset.py
-------------------
Generates a realistic synthetic ride-sharing dataset (~10,000 rows)
simulating Uber/Ola-style trip data.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

# ── Reproducibility ──────────────────────────────────────────────────────────
np.random.seed(42)
random.seed(42)

# ── Constants ─────────────────────────────────────────────────────────────────
N_ROWS = 10_000
START_DATE = datetime(2024, 1, 1)
END_DATE   = datetime(2024, 6, 30)

PICKUP_LOCATIONS = [
    "Downtown",   "Airport",    "Suburbs",     "University",
    "Mall",       "Hospital",   "Tech Park",   "Railway Station",
    "Hotel Zone", "Old City",
]

DROP_LOCATIONS = PICKUP_LOCATIONS.copy()

# Demand weights by location (higher = more rides originate here)
PICKUP_WEIGHTS = [0.18, 0.15, 0.10, 0.12, 0.08,
                  0.07, 0.11, 0.09, 0.06, 0.04]

# Hourly demand profile (0-23)
HOURLY_DEMAND = [
    0.5, 0.3, 0.2, 0.2, 0.3, 0.6,   # 00-05
    1.2, 2.0, 2.5, 1.8, 1.5, 1.6,   # 06-11
    1.7, 1.4, 1.3, 1.4, 1.7, 2.2,   # 12-17
    2.8, 2.4, 1.9, 1.4, 1.0, 0.7,   # 18-23
]
HOURLY_WEIGHTS = np.array(HOURLY_DEMAND) / sum(HOURLY_DEMAND)

def _random_datetime(start: datetime, end: datetime) -> datetime:
    delta = end - start
    seconds = int(delta.total_seconds())
    return start + timedelta(seconds=random.randint(0, seconds))

def _hour_biased_datetime(start: datetime, end: datetime) -> datetime:
    """Pick a random date then bias the hour using HOURLY_WEIGHTS."""
    base = _random_datetime(start, end)
    hour = np.random.choice(range(24), p=HOURLY_WEIGHTS)
    minute = random.randint(0, 59)
    second = random.randint(0, 59)
    return base.replace(hour=hour, minute=minute, second=second)

def _surge_multiplier(hour: int, pickup: str) -> float:
    """Return a surge multiplier; higher chance during peak hours & airport."""
    peak = hour in range(7, 10) or hour in range(17, 21)
    airport_boost = pickup == "Airport"
    base_prob = 0.35 if peak else 0.10
    if airport_boost:
        base_prob = min(base_prob + 0.15, 0.70)
    if random.random() < base_prob:
        # Surge: 1.2× – 3.0×
        choices = [1.2, 1.5, 1.8, 2.0, 2.5, 3.0]
        weights = [0.30, 0.28, 0.18, 0.12, 0.08, 0.04]
        return random.choices(choices, weights=weights)[0]
    return 1.0

def _fare(distance_km: float, surge: float) -> float:
    base_fare  = 2.50
    per_km     = 1.20
    raw        = base_fare + per_km * distance_km
    return round(raw * surge + random.uniform(-0.5, 0.5), 2)

def generate(n: int = N_ROWS) -> pd.DataFrame:
    records = []
    for i in range(1, n + 1):
        dt       = _hour_biased_datetime(START_DATE, END_DATE)
        pickup   = random.choices(PICKUP_LOCATIONS, weights=PICKUP_WEIGHTS)[0]
        drop     = random.choice([l for l in DROP_LOCATIONS if l != pickup])
        distance = round(random.uniform(1.0, 40.0), 2)
        surge    = _surge_multiplier(dt.hour, pickup)
        fare     = _fare(distance, surge)
        driver   = f"DRV{random.randint(1000, 5000):04d}"
        rating   = round(random.choices(
            [3.0, 3.5, 4.0, 4.5, 5.0],
            weights=[0.03, 0.07, 0.20, 0.45, 0.25])[0], 1)

        records.append({
            "ride_id"          : f"RD{i:06d}",
            "date"             : dt.strftime("%Y-%m-%d"),
            "time"             : dt.strftime("%H:%M:%S"),
            "pickup_location"  : pickup,
            "drop_location"    : drop,
            "ride_distance"    : distance,
            "fare_amount"      : fare,
            "surge_multiplier" : surge,
            "driver_id"        : driver,
            "customer_rating"  : rating,
        })

    df = pd.DataFrame(records)

    # ── Inject ~2 % nulls and ~0.5 % duplicates for cleaning exercise ────────
    null_idx = df.sample(frac=0.02).index
    df.loc[null_idx, "customer_rating"] = np.nan

    dup_rows = df.sample(frac=0.005)
    df = pd.concat([df, dup_rows], ignore_index=True)

    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    return df


if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    df = generate()
    df.to_csv("data/ride_sharing_data_raw.csv", index=False)
    print(f"✅  Dataset saved → data/ride_sharing_data_raw.csv  ({len(df):,} rows)")
    print(df.head())
