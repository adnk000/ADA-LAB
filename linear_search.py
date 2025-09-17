def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i  # Return the index if found
    return -1  # Return -1 if not found

# Accept array input from user
arr = list(map(int, input("Enter the elements of the array separated by spaces: ").split()))
target = int(input("Enter the element to search: "))

result = linear_search(arr, target)

if result != -1:
    print(f"Element {target} found at position {result + 1}")
else:
    print(f"Element {target} not found in the array.")

    