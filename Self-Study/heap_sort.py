from build_heap import build_heap
from heapify import heapify


def heap_sort(arr: list) -> list:
    n = len(arr)
    build_heap(arr)

    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)
    return arr
