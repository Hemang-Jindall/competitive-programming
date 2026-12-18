t = int(input())

for _ in range(t):
    x, y, k = map(int, input().split())

    d = y - x
    monocarp = 0

    m = min(k, max(0, d - x + 1))

    for i in range(m):
        monocarp += d % (x + i)

    monocarp += (k - m) * d

    print(monocarp)