
import csv
import json
import unittest
from pathlib import Path
from datetime import date
from collections import Counter

ROOT = Path(__file__).resolve().parents[2]
CSV_PATH = ROOT / "tuan_1" / "data" / "sales.csv"

COLUMNS = [
    "order_id",
    "order_date",
    "product",
    "category",
    "quantity",
    "unit_price",
    "city"
]


def analyze_source():
    with CSV_PATH.open(
        encoding="utf-8-sig", newline=""
    ) as f:
        reader = csv.DictReader(f)

        if reader.fieldnames != COLUMNS:
            raise ValueError("Invalid CSV schema")

        rows = [
            tuple(row[c] for c in COLUMNS)
            for row in reader
        ]

    input_rows = len(rows)

    trimmed_fields = sum(
        value != value.strip(" ")
        for row in rows
        for value in row
    )

    normalized = [
        tuple(value.strip(" ") for value in row)
        for row in rows
    ]

    dedup = list(dict.fromkeys(normalized))

    duplicates_removed = input_rows - len(dedup)

    missing_product = sum(
        not row[2] for row in dedup
    )

    negative_quantity = sum(
        row[4] == "-1" for row in dedup
    )

    missing_price = sum(
        not row[5] for row in dedup
    )

    id_counts = Counter(
        row[0] for row in dedup if row[0]
    )

    conflict_rows_removed = sum(
        id_counts[row[0]] > 1 for row in dedup
    )

    valid = []

    for row in dedup:
        if not all(row):
            continue

        if id_counts[row[0]] > 1:
            continue

        try:
            order_date = date.fromisoformat(row[1])
            quantity = int(row[4])
            unit_price = int(row[5])
        except ValueError:
            continue

        if order_date.isoformat() != row[1]:
            continue

        if not 0 < quantity <= 2147483647:
            continue

        if not 0 < unit_price < 10**18:
            continue

        valid.append(row)

    output_rows = len(valid)

    return {
        "input_rows": input_rows,
        "after_dedup_rows": len(dedup),
        "duplicates_removed": duplicates_removed,
        "missing_product": missing_product,
        "negative_quantity": negative_quantity,
        "missing_price": missing_price,
        "conflict_rows_removed": conflict_rows_removed,
        "invalid_rows_removed": len(dedup) - output_rows,
        "trimmed_fields": trimmed_fields,
        "output_rows": output_rows,
        "removed_rows": input_rows - output_rows,
        "unique_valid_ids": len({
            row[0] for row in valid
        }),
        "retention_pct": round(
            100 * output_rows / input_rows, 2
        ) if input_rows else 0.0
    }


class TestSourceQuality(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.metrics = analyze_source()

        print("\nSOURCE_QUALITY_METRICS")

        print(json.dumps(
            cls.metrics,
            indent=4
        ))

    def test_01_input_rows(self):
        self.assertEqual(
            self.metrics["input_rows"], 10100
        )

    def test_02_duplicates(self):
        self.assertEqual(
            self.metrics["duplicates_removed"], 100
        )
        self.assertEqual(
            self.metrics["after_dedup_rows"], 10000
        )

    def test_03_missing_product(self):
        self.assertEqual(
            self.metrics["missing_product"], 100
        )

    def test_04_negative_quantity(self):
        self.assertEqual(
            self.metrics["negative_quantity"], 66
        )

    def test_05_missing_price(self):
        self.assertEqual(
            self.metrics["missing_price"], 50
        )

    def test_06_whitespace(self):
        self.assertEqual(
            self.metrics["trimmed_fields"], 40
        )

    def test_07_invalid_rows(self):
        self.assertEqual(
            self.metrics["invalid_rows_removed"], 133
        )

    def test_08_valid_output(self):
        self.assertEqual(
            self.metrics["output_rows"], 9867
        )
        self.assertEqual(
            self.metrics["unique_valid_ids"], 9867
        )

    def test_09_quality_metrics(self):
        self.assertEqual(
            self.metrics["removed_rows"], 233
        )
        self.assertEqual(
            self.metrics["retention_pct"], 97.69
        )
        self.assertEqual(
            self.metrics["conflict_rows_removed"], 0
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
