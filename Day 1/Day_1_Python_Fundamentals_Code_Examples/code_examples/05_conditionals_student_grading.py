"""Demonstrates if, elif and else with a student grading example."""

try:
    marks = float(input("Enter marks out of 100: "))

    if not 0 <= marks <= 100:
        print("Marks must be between 0 and 100.")
    elif 31 <= marks <= 60:
        print("Grade: C")
    elif 61 <= marks <= 80:
        print("Grade: B")
    else:
        print("Grade: A")

except ValueError:
    print("Please enter a numeric value for marks.")
