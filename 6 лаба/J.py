n, m = map(int, input().split())

z = []
for x in range(m):
    u, v = map(int, input().split())
    z.append((u, v))

p = list(map(int, input().split()))

z1 = [0] * (n + 1)
for x in range(n):
    z1[p[x]] = x

f = True
for u, v in z:
    if z1[u] > z1[v]:
        f = False
        break

if f:
    print("YES")
else:
    print("NO")
