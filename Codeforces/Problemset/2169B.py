t = int(input())

for _ in range(t):
    lesser = 0
    greater = 0

    n, a = map(int, input().split())
    arr = list(map(int, input().split()))

    for i in range(n):
        if arr[i] > a:
            greater += 1
        elif arr[i] < a:
            lesser += 1
        else:
            continue

    if lesser>greater:
        print(a-1)
    elif lesser<greater:
        print(a+1)
    else:
        print(a+1)