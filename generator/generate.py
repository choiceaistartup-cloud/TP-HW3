import os
import sys
import csv
import random

NUM_ROWS = 50
COLUMNS = ["year", "rating", "pages", "genre"]

def generate_row():
    return {
        "year": random.randint(1950, 2025),
        "rating": round(random.uniform(1.0, 10.0), 2),
        "pages": random.randint(80, 900),
        "genre": random.choice(["fiction", "science", "history"]),
    }

OUTPUT_DIR = sys.argv[1] if len(sys.argv) > 1 else "/data"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "data.csv")
os.makedirs(OUTPUT_DIR, exist_ok=True)
rows = [generate_row() for _ in range(NUM_ROWS)]

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=COLUMNS)
    writer.writeheader()
    writer.writerows(rows)

