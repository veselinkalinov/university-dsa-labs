A = [6, 2, 4, 6, 3, 2, 5, 4]
low = min(A)
high = max(A)
P = [0 for _ in range(high - low + 1)]

for i in range(len(A)):
    P[A[i] - low] += 1

result = []
for i in range(len(P)):
    for j in range(P[i]):
        result.append(i + low)

print(result)
