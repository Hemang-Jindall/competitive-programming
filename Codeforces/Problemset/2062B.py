t = int(input())

for _ in range(t):
    n = int(input())

    arr = list(map(int, input().split()))

    possible = True

    for i in range(n):
        if arr[i] > 2 * max(i, n-i -1):
            continue
        else:
            possible = False

    if possible:
        print("YES")
    else:
        print("NO")
