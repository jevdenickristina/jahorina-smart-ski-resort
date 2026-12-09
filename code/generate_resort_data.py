"""
Generate synthetic daily operational data for the Jahorina Smart Ski Resort project.
Period: 2025-12-01 through 2026-03-31 (inclusive), 121 daily records.

This is synthetic demonstration data, not official Jahorina resort statistics.
The fixed random seed makes the dataset reproducible.
"""
import csv
import random
from datetime import date, timedelta

OUTPUT_FILE = "jahorina_resort_daily_2025_2026.csv"
SEED = 20261204

def generate_data():
    rng = random.Random(SEED)
    start = date(2025, 12, 1)
    end = date(2026, 3, 31)
    rows = []
    current = start

    while current <= end:
        weekend = current.weekday() >= 5
        seasonal = {12: 0.78, 1: 1.00, 2: 0.96, 3: 0.72}[current.month]
        weekend_factor = 1.38 if weekend else 1.0

        peak_period = (
            date(2025, 12, 20) <= current <= date(2026, 1, 5)
            or date(2026, 2, 14) <= current <= date(2026, 2, 22)
        )
        holiday_travel_factor = 1.22 if peak_period else 1.0

        # Represents synthetic day-to-day operating conditions.
        # Actual weather will be collected separately from Open-Meteo.
        condition_factor = rng.uniform(0.72, 1.08)
        visitors = round(820 * seasonal * weekend_factor *
                         holiday_travel_factor * condition_factor)
        visitors = max(120, visitors)

        ski_passes = round(visitors * rng.uniform(0.72, 0.91))
        lift_rides = round(visitors * rng.uniform(3.2, 5.8))

        operating_draw = rng.random()
        if operating_draw < 0.08:
            open_lifts = rng.randint(4, 6)
        elif operating_draw < 0.28:
            open_lifts = rng.randint(6, 7)
        else:
            open_lifts = rng.randint(7, 9)

        rows.append({
            "date": current.isoformat(),
            "visitors": visitors,
            "ski_passes": ski_passes,
            "lift_rides": lift_rides,
            "open_lifts": open_lifts
        })
        current += timedelta(days=1)

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["date", "visitors", "ski_passes", "lift_rides", "open_lifts"]
        )
        writer.writeheader()
        writer.writerows(rows)

    print(f"Created {len(rows)} daily records in {OUTPUT_FILE}")

if __name__ == "__main__":
    generate_data()
