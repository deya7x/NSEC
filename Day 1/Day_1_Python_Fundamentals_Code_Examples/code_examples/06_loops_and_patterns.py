"""Demonstrates for, while, range(), break, continue and nested loops."""

print("Multiplication table")
number = 6
for multiplier in range(1, 11):
    print(f"{number} x {multiplier} = {number * multiplier}")

print("\nSum of numbers from 1 to 5")
count = 1
total = 0
while count <= 5:
    total += count
    count += 1
print("Total:", total)

print("\nOdd numbers below 10 (continue skips even numbers)")
for value in range(1, 10):
    if value % 2 == 0:
        continue
    print(value, end=" ")
print()

print("\nStop when the number reaches 4 (break)")
for value in range(1, 8):
    if value == 4:
        break
    print(value, end=" ")
print()

print("\nSmall grid using nested loops")
for row in range(1, 4):
    for column in range(1, 4):
        print(f"({row},{column})", end=" ")
    print()
