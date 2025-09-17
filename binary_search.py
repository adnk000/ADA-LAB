def binary_search(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid  # Return the index if found
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1  # Return -1 if not found

# Accept array input from user
arr = list(map(int, input("Enter the elements of the array separated by spaces: ").split()))

# Sort the array before binary search
arr.sort()
print("Sorted array for binary search:", arr)

target = int(input("Enter the element to search: "))

result = binary_search(arr, target)

if result != -1:
    print(f"Element {target} found at position {result + 1}")
else:
    print(f"Element {target} not found in the array.")

    