import json
from pathlib import Path
from test_source_quality import analyze_source

ROOT = Path(__file__).resolve().parents[2]

LOG_PATH = (
    ROOT / "tuan_2" / "evidence"
    / "cloudwatch-output.json"
)

METRICS = [
    "input_rows",
    "duplicates_removed",
    "invalid_rows_removed",
    "trimmed_fields",
    "output_rows",
    "removed_rows",
    "retention_pct"
]


def load_glue_metrics():
    with LOG_PATH.open(encoding="utf-8-sig") as f:
        logs = json.load(f)

    matches = []

    for event in logs["events"]:
        for line in event["message"].splitlines():
            if line.startswith("QUALITY_METRICS "):
                metrics = json.loads(
                    line.split("QUALITY_METRICS ", 1)[1]
                )
                matches.append(metrics)

    if len(matches) != 1:
        raise ValueError(
            "Expected exactly one QUALITY_METRICS record"
        )

    return matches[0]


def main():
    source = analyze_source()
    glue = load_glue_metrics()

    passed = 0

    print("=" * 72)
    print("AWS GLUE ETL - DATA QUALITY COMPARISON")
    print("Student: 24110061 - Tran Nguyen Tan Tien")
    print("=" * 72)

    print(
        f"{'Metric':<25}"
        f"{'Source':>12}"
        f"{'Glue':>12}"
        f"{'Result':>10}"
    )

    print("-" * 72)

    for metric in METRICS:
        expected = source[metric]
        actual = glue[metric]

        success = expected == actual
        status = "PASS" if success else "FAIL"

        if success:
            passed += 1

        print(
            f"{metric:<25}"
            f"{expected:>12}"
            f"{actual:>12}"
            f"{status:>10}"
        )

    print("-" * 72)
    print(f"RESULT: {passed}/{len(METRICS)} PASS")

    if passed == len(METRICS):
        print("ALL QUALITY METRICS MATCH")
    else:
        print("QUALITY METRICS MISMATCH")

    print("=" * 72)

    return 0 if passed == len(METRICS) else 1


if __name__ == "__main__":
    raise SystemExit(main())