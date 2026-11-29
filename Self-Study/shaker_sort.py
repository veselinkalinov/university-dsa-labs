def shaker_sort(arr: list) -> list:
    left = 0
    right = len(arr) - 1

    while left < right:
        swapped = False

        # Forward pass
        for j in range(left, right):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break

        right -= 1
        swapped = False

        # Backward pass
        for j in range(right, left, -1):
            if arr[j - 1] > arr[j]:
                arr[j - 1], arr[j] = arr[j], arr[j - 1]
                swapped = True

        if not swapped:
            break

        left += 1

    return arr
