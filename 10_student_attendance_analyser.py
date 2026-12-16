"""Day 2 integrated exercise: student attendance analyser.

Demonstrates CSV file input, dictionaries, functions, comprehensions,
validation and CSV report output. Run: python 10_student_attendance_analyser.py
"""

import csv
from pathlib import Path

FOLDER = Path(__file__).resolve().parent
SOURCE = FOLDER / "class_attendance.csv"
REPORT = FOLDER / "class_attendance_report.csv"


def create_input_if_missing() -> None:
    """Create a small sample dataset for a first run."""
    if SOURCE.exists():
        return
    sample_rows = [
        {"student_id": "STU101", "name": "Asha", "present": 18, "total": 20},
        {"student_id": "STU102", "name": "Ravi", "present": 14, "total": 20},
        {"student_id": "STU103", "name": "Mina", "present": 20, "total": 20},
        {"student_id": "STU104", "name": "Kabir", "present": 11, "total": 20},
    ]
    with SOURCE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["student_id", "name", "present", "total"])
        writer.writeheader()
        writer.writerows(sample_rows)


def attendance_percentage(present: int, total: int) -> float:
    """Calculate attendance percentage after checking the count values."""
    if total <= 0:
        raise ValueError("Total days must be greater than zero")
    if present < 0 or present > total:
        raise ValueError("Present days must be between zero and total days")
    return round(present / total * 100, 1)


def load_students() -> list[dict[str, str | int | float]]:
    """Read rows and convert them into a list of structured dictionaries."""
    students: list[dict[str, str | int | float]] = []
    with SOURCE.open("r", newline="", encoding="utf-8") as file:
        for line_number, row in enumerate(csv.DictReader(file), start=2):
            try:
                student_id = (row["student_id"] or "").strip()
                name = (row["name"] or "").strip()
                present = int(row["present"])
                total = int(row["total"])
                if not student_id or not name:
                    raise ValueError("student ID and name are required")
                percentage = attendance_percentage(present, total)
            except (KeyError, TypeError, ValueError) as error:
                print(f"Skipping line {line_number}: {error}")
                continue

            students.append({
                "student_id": student_id,
                "name": name,
                "present": present,
                "total": total,
                "percentage": percentage,
            })
    return students


def write_report(students: list[dict[str, str | int | float]]) -> None:
    """Write a clean report as CSV."""
    fieldnames = ["student_id", "name", "present", "total", "percentage", "status"]
    with REPORT.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for student in students:
            row = dict(student)
            row["status"] = "Below 75%" if student["percentage"] < 75 else "OK"
            writer.writerow(row)


def main() -> None:
    create_input_if_missing()
    students = load_students()

    # A dictionary provides direct lookup by student ID.
    students_by_id = {student["student_id"]: student for student in students}

    # A comprehension filters the students requiring attention.
    below_threshold = [
        student for student in students_by_id.values()
        if student["percentage"] < 75
    ]

    print("Student attendance:")
    for student in students_by_id.values():
        print(f"{student['student_id']} | {student['name']:<8} | {student['percentage']:>5.1f}%")

    print("\nStudents below 75%:", [student["name"] for student in below_threshold])
    write_report(students)
    print(f"Report written to: {REPORT.name}")


if __name__ == "__main__":
    main()
