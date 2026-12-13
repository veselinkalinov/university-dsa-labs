def merge(a: list, b: list) -> list:
    c = []
    i = 0
    j = 0
    while i < len(a) and j < len(b):
        if a[i] < b[j]:
            c.append(a[i])
            i += 1
        elif a[i] == b[j]:
            c.append(a[i])
            i += 1
        else:
            c.append(b[j])
            j += 1

    if i < len(a):
        for i in range(i, len(a)):
            c.append(a[i])
    elif j < len(b):
        for j in range(j, len(b)):
            c.append(b[j])

    return c


if __name__ == "__main__":
    ...
