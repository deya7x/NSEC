"""Day 2 example 3: sets for uniqueness and group comparison."""

# The list preserves the order and duplicates of submitted registrations.
submitted_ids = ["STU01", "STU02", "STU01", "STU03", "STU04", "STU02"]
unique_ids = set(submitted_ids)

print("Total submissions:", len(submitted_ids))
print("Unique students  :", len(unique_ids))
print("Unique IDs       :", sorted(unique_ids))

# Identify duplicates by comparing total submissions with the unique set.
seen = set()
duplicates = set()
for student_id in submitted_ids:
    if student_id in seen:
        duplicates.add(student_id)
    seen.add(student_id)
print("Duplicate IDs    :", sorted(duplicates))

# Set operations: students attending two different workshops.
python_workshop = {"Asha", "Ravi", "Mina", "Kabir"}
robotics_workshop = {"Ravi", "Mina", "Neha"}

print("Either workshop  :", sorted(python_workshop | robotics_workshop))
print("Both workshops   :", sorted(python_workshop & robotics_workshop))
print("Only Python      :", sorted(python_workshop - robotics_workshop))
