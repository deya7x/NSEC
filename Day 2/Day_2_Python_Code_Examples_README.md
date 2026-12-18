# Day 2 – Python Collections, Functions and Practical Programming

These are standalone teaching examples for the Day 2 course. They use only the Python standard library and are designed to run with Python 3.10 or later.

## Running the examples

1. Extract the ZIP file.
2. Open a terminal in the `code_examples` folder.
3. Run a script, for example:

```bash
python 01_string_cleaning.py
```

On some systems, the command may be `python3`.

## Example index

| File | Concepts demonstrated | Practical context |
|---|---|---|
| `01_string_cleaning.py` | strip, lower, partition, split, replace, basic checks | Clean student email and product code input |
| `02_lists_tuples_shopping_cart.py` | List creation, append, iteration, sum, slicing, tuple unpacking | Shopping cart and coordinates |
| `03_sets_registration_analysis.py` | Set conversion, uniqueness, membership, union, intersection, difference | Workshop registrations and duplicate detection |
| `04_dictionary_inventory.py` | Dictionary lookup, get, update, pop, iteration, functions | Product inventory lookup and stock update |
| `05_functions_student_grading.py` | def, parameters, defaults, return values, function composition | Student grade report |
| `06_comprehensions_attendance.py` | List and dictionary comprehensions, filtering | Attendance percentage report |
| `07_file_handling_csv.py` | pathlib, open, DictReader, DictWriter, validation | Attendance CSV input and summary output |
| `08_exception_handling.py` | try, except, else, finally, raising ValueError | Quantity input validation |
| `09_modules_demo/` | Importing a function from a user-defined module | Reusable billing/discount utility |
| `10_student_attendance_analyser.py` | Collections, functions, comprehensions, CSV, exceptions together | Integrated attendance analyser |

## Notes for instructors

- Run one example immediately after teaching the corresponding concept.
- Ask students to modify the example rather than only copy it.
- For `01_string_cleaning.py`, explain that the email check is intentionally basic and is not complete email validation.
- `07_file_handling_csv.py` and `10_student_attendance_analyser.py` create sample CSV files on first run and write their output files in the same folder.
- `09_modules_demo/shop.py` must be run from inside its folder, so Python can locate `discount_utils.py`.

## Suggested modifications for students

1. Add a new item and a coupon code to the shopping cart example.
2. Detect which workshop participants registered for exactly one workshop.
3. Add a new product to the inventory and prevent selling more than the available stock.
4. Add grade cut-offs as named constants to the grading program.
5. Change the attendance threshold from 75% to 80%.
6. Add a new column to the CSV report, such as `attendance_category`.
7. Add validation for blank student names and negative counts.
8. Add another function to the discount module for calculating tax.
