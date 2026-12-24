t = int(input())

for _ in range(t):
    n = int(input())

    arr = list(map(str, input()))

    h = arr.count("-")
    u = arr.count("_")
    n = h//2

    print(u*n*(h-n))