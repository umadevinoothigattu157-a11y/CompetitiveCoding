# cook your dish here

t = int(input())

for _ in range(t):
    x, y, z = map(int, input().split())

    breaks = (x - 1) // 3
    total = x * y + breaks * z

    print(total)
