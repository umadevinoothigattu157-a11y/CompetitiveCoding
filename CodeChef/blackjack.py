
t = int(input())

for _ in range(t):
    a, b = map(int, input().split())

    c = 21 - (a + b)

    if 1 <= c <= 10:
        print(c)
    else:
        print(-1)
