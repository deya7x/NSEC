"""Day 2 example 6: list and dictionary comprehensions."""

attendance = {
    "Asha": (18, 20),
    "Ravi": (14, 20),
    "Mina": (20, 20),
    "Kabir": (11, 20),
}

# Build a dictionary containing attendance percentages.
percentages = {
    name: round(present / total * 100, 1)
    for name, (present, total) in attendance.items()
    if total > 0
}

# Filter students below the 75% threshold.
low_attendance = [
    name for name, percentage in percentages.items()
    if percentage < 75
]

print("Attendance percentages:")
for name, percentage in percentages.items():
    print(f"{name}: {percentage:.1f}%")

print("Below 75%:", low_attendance)
