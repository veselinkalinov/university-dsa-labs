def shell_sort(arr: list) -> list:
    gap = len(arr) // 2

    while gap > 0:
        for i in range(gap, len(arr)):
            key = arr[i]
            j = i - gap

            while j >= 0 and arr[j] > key:
                arr[j + gap] = arr[j]
                j -= gap

            arr[j + gap] = key

        gap //= 2

    return arr
