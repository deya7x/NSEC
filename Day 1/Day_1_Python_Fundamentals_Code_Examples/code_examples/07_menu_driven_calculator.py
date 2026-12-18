"""A small menu-driven calculator using input, conditions and repetition."""

while True:
    print("\n--- Calculator ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice = input("Choose an option (1-5): ").strip()

    if choice == "5":
        print("Calculator closed. Goodbye!")
        break

    if choice not in {"1", "2", "3", "4"}:
        print("Invalid option. Please choose 1 to 5.")
        continue

    try:
        first = float(input("Enter the first number: "))
        second = float(input("Enter the second number: "))
    except ValueError:
        print("Please enter valid numbers.")
        continue

    if choice == "1":
        result = first + second
    elif choice == "2":
        result = first - second
    elif choice == "3":
        result = first * second
    else:
        if second == 0:
            print("Cannot divide by zero.")
            continue
        result = first / second

    print(f"Result: {result:g}")
