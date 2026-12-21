#https://codeforces.com/problemset/problem/2232/B

t = int(input())

for _ in range(t):

    n = int(input())

    arr = list(map(int, input().split()))

    total = 0

    ans = float('inf')

    for j in range(n):
        total += arr[j]
        average = total//(j+1)
        ans = min(ans, average)
        print(ans, end = " ")

    print()

#found the greedy solution myself, had to get help debugging code