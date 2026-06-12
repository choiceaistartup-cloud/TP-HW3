import os
import sys
import csv
import random

NUM_ROWS = 50
COLUMNS = ["product", "price", "stock", "category"]

def generate_row():
    return {
        "product": random.choice(["Smartphone", "Laptop", "Headphones", "Monitor", "Keyboard", "Mouse"]),
        "price": round(random.uniform(10.0, 2000.0), 2),
        "stock": random.randint(0, 300),
        "category": random.choice(["Electronics", "Accessories", "Peripherals"]),
    }

OUTPUT_DIR = sys.argv[1] if len(sys.argv) > 1 else "/data"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "data.csv")
os.makedirs(OUTPUT_DIR, exist_ok=True)
rows = [generate_row() for _ in range(NUM_ROWS)]

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=COLUMNS)
    writer.writeheader()
    writer.writerows(rows)

