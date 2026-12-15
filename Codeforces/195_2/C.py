#brute force

t = int(input())

for _ in range(t):
    n, k = map(int, input().split())

    arr = list(map(int, input().split()))

    sum = 0

    count = 0

    length = 0

    for i in range(n):
        for j in range(i,n):
            sum += arr[j]
            length+=1
            if length>k:
                if sum % k == 0:
                    count+=1
        sum = 0
        length = 0
    print(count)

# need to get it down from the O(n^2)