"""Day 4: Bubble, selection, insertion and merge sort; compare with sorted()."""



def bubble_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:  # already sorted — stop early
            break
    return arr   


def selection_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr   


def insertion_sort(values: list[int]) -> list[int]:
    result = values.copy()
    for index in range(1, len(result)):
        current = result[index]
        position = index - 1
        while position >= 0 and result[position] > current:
            result[position + 1] = result[position]
            position -= 1
        result[position + 1] = current
    return result


def merge_sort(values: list[int]) -> list[int]:
    if len(values) <= 1:
        return values.copy()
    middle = len(values) // 2
    left = merge_sort(values[:middle])
    right = merge_sort(values[middle:])
    merged: list[int] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def main() -> None:
    marks = [72, 91, 65, 88, 72, 95, 54]
    print("Original:", marks)
    for name, algorithm in [
        ("Bubble", bubble_sort),
        ("Selection", selection_sort),
        ("Insertion", insertion_sort),
        ("Merge", merge_sort),
        ("Built-in sorted", sorted),
    ]:
        print(f"{name:16} -> {algorithm(marks)}")

    # Sorting records: sort products by price using a key function.
    products = [
        {"name": "Notebook", "price": 55},
        {"name": "Pen pack", "price": 35},
        {"name": "Backpack", "price": 850},
    ]
    by_price = sorted(products, key=lambda product: product["price"])
    print("Products by price:", by_price)


if __name__ == "__main__":
    main()
