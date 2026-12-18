"""Day 2 example 7: write and read CSV files using csv.DictReader/DictWriter.

The script creates its own sample input file next to this script, then writes
an attendance summary CSV in the same folder.
"""

import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "attendance_sample.csv"
OUTPUT_FILE = BASE_DIR / "attendance_summary.csv"


def create_sample_file() -> None:
    """Create a small input file so the example runs immediately."""
    rows = [
        {"student_name": "Asha", "days_present": 18, "total_days": 20},
        {"student_name": "Ravi", "days_present": 14, "total_days": 20},
        {"student_name": "Mina", "days_present": 20, "total_days": 20},
    ]
    with INPUT_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["student_name", "days_present", "total_days"])
        writer.writeheader()
        writer.writerows(rows)


def process_attendance() -> list[dict[str, str | float]]:
    """Read CSV rows, convert values and calculate attendance percentage."""
    results: list[dict[str, str | float]] = []
    with INPUT_FILE.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row_number, row in enumerate(reader, start=2):
            try:
                name = (row["student_name"] or "").strip()
                present = int(row["days_present"])
                total = int(row["total_days"])
                if not name:
                    raise ValueError("student_name is empty")
                if total <= 0 or present < 0 or present > total:
                    raise ValueError("attendance counts are outside the valid range")
            except (TypeError, ValueError, KeyError) as error:
                print(f"Skipping row {row_number}: {error}")
                continue

            percentage = round(present / total * 100, 1)
            results.append({"student_name": name, "attendance_percentage": percentage})
    return results


def main() -> None:
    create_sample_file()
    results = process_attendance()

    with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as file:
        fieldnames = ["student_name", "attendance_percentage"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    print("Attendance report:")
    for row in results:
        print(f"{row['student_name']}: {row['attendance_percentage']:.1f}%")
    print(f"\nWrote: {OUTPUT_FILE.name}")


if __name__ == "__main__":
    main()
