# Day 1 — Python Fundamentals: Code Examples

These beginner-friendly examples accompany the Day 1 presentation **Introduction to Python and Programming Fundamentals**.

## Requirements

- Python 3.9 or later recommended
- No external packages are required; all examples use the Python standard library.

## How to run

1. Download and extract the ZIP file.
2. Open a terminal in the extracted `code_examples` folder.
3. Run one file at a time, for example:

```bash
python 01_hello_and_input.py
```

On some systems, use `python3` instead of `python`.

## Files and concepts

| File | Concepts demonstrated |
|---|---|
| `01_hello_and_input.py` | `print()`, `input()`, variables, f-strings |
| `02_variables_and_data_types.py` | Variables, `str`, `int`, `float`, `bool`, `type()` |
| `03_type_conversion.py` | `int()`, `float()`, input validation, `try/except` |
| `04_operators.py` | Arithmetic, comparison, logical and modulo operators |
| `05_conditionals_student_grading.py` | `if`, `elif`, `else`, range validation |
| `06_loops_and_patterns.py` | `for`, `while`, `range()`, nested loops, `break`, `continue` |
| `07_menu_driven_calculator.py` | Menu loop, conditions, arithmetic, validation and division-by-zero handling |
| `08_electricity_bill_calculator.py` | Integrated mini-project using input, numeric conversion, conditions and formatted output |

## Electricity bill exercise: illustrative rates

The final exercise uses sample rates only:

- First 100 units: Rs. 3 per unit
- Next 100 units: Rs. 5 per unit
- Above 200 units: Rs. 7 per unit

These are teaching values, not an actual electricity provider's tariff.

## Suggested student practice

- Add a GST percentage to the shopping/bill calculations.
- Add input validation to reject negative quantities or marks.
- Extend the calculator with modulus (`%`) and exponentiation (`**`).
- Change the grade bands and test the boundary marks.
- Add a fixed service charge to the electricity bill.
