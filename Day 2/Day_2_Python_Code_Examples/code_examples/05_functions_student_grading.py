"""Day 2 example 5: reusable functions, parameters, defaults and return values."""


def calculate_average(marks: list[float]) -> float:
    """Return the average mark; return 0 for an empty list."""
    if not marks:
        return 0.0
    return sum(marks) / len(marks)


def get_grade(average: float, pass_mark: float = 40.0) -> str:
    """Map an average mark to a simple grade label."""
    if average >= 80:
        return "A"
    if average >= 65:
        return "B"
    if average >= pass_mark:
        return "C"
    return "Needs Improvement"


def format_report(student_name: str, marks: list[float], pass_mark: float = 40.0) -> str:
    """Compose a student report by reusing the smaller functions."""
    average = calculate_average(marks)
    grade = get_grade(average, pass_mark=pass_mark)
    return f"{student_name}: average={average:.1f}, grade={grade}"


if __name__ == "__main__":
    print(format_report("Asha", [78, 91, 84]))
    print(format_report("Ravi", [38, 42, 35], pass_mark=40))
    print(format_report("Mina", []))
