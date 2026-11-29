def bubble_sort(arr: list) -> list:
    for i in range(len(arr) - 1):
        swapped = False
        for j in range(1, len(arr) - i):
            if arr[j - 1] > arr[j]:
                arr[j - 1], arr[j] = arr[j], arr[j - 1]
                swapped = True
        if not swapped:
            break
    return arr
