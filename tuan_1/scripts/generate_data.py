
import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)

products = [
    ("Mouse", "Accessories", 150000),
    ("Keyboard", "Accessories", 350000),
    ("Monitor", "Monitor", 2500000),
    ("RAM 16GB", "RAM", 1200000),
    ("SSD 1TB", "Storage", 1800000),
    ("RTX 3050", "GPU", 5000000),
    ("Ryzen 5 7500F", "CPU", 2800000)
]

cities = ["HCM", "Ha Noi", "Da Nang", "Dong Nai"]

output = Path(__file__).resolve().parents[1] / "data" / "sales.csv"
output.parent.mkdir(parents=True, exist_ok=True)

rows = []

for i in range(1, 10001):
    product, category, price = random.choice(products)

    order_date = date(2026, 1, 1) + timedelta(
        days=random.randint(0, 334)
    )

    row = [
        f"ORD{i:05d}",
        order_date.isoformat(),
        product,
        category,
        random.randint(1, 5),
        price,
        random.choice(cities)
    ]


    if i % 100 == 0:
        row[2] = ""

    if i % 150 == 0:
        row[4] = -1

    if i % 200 == 0:
        row[5] = ""

    if i % 250 == 0:
        row[6] = "  HCM  "

    rows.append(row)

rows.extend(rows[:100])

with open(output, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)

    writer.writerow([
        "order_id",
        "order_date",
        "product",
        "category",
        "quantity",
        "unit_price",
        "city"
    ])

    writer.writerows(rows)

print("Created:", output)
print("Total rows:", len(rows))
