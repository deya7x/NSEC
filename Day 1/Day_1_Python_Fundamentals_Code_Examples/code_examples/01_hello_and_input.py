"""Demonstrates print(), input(), variables and formatted output."""

name = input("Enter your name: ").strip()
city = input("Which city are you from? ").strip()

if not name:
    name = "Student"
if not city:
    city = "your city"

print("\n--- Welcome ---")
print("Hello", name)
print(f"You are from {city}.")
print(f"Welcome to Python, {name}!")
