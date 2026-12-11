from heapify import heapify


def build_heap(arr: list) -> None:
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)


arr = [4, 10, 3, 5, 1, 8, 2]

build_heap(arr)

print(arr)
# [10, 5, 8, 4, 1, 3, 2]
