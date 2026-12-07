def heapify(arr: list, n: int, i: int) -> None:
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left
    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)


if __name__ == "__main__":
    arr = [5, 40, 30, 25, 35, 10, 20]

    heapify(arr, len(arr), 0)

    print(arr)
    # [40, 35, 30, 25, 5, 10, 20]
