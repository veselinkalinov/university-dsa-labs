def quick_sort(arr: list, left: int, right: int):
    if left >= right:
        return

    pivot = arr[(left + right) // 2]

    i = left
    j = right

    while i <= j:
        while arr[i] < pivot:
            i += 1

        while arr[j] > pivot:
            j -= 1

        if i <= j:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
            j -= 1

    quick_sort(arr, left, j)
    quick_sort(arr, i, right)


if __name__ == "__main__":
    arr = [4, 9, 2, 7, 6, 1, 8, 3]

    quick_sort(arr, 0, len(arr) - 1)

    print(arr)
