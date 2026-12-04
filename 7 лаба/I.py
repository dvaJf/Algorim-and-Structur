n, m = map(int, input().split())

z = []
for x in range(n):
    r = [10**10] * n
    r[x] = 0
    z.append(r)

for x in range(m):
    u, v, w = map(int, input().split())
    if w < z[u - 1][v - 1]:
        z[u - 1][v - 1] = w
        z[v - 1][u - 1] = w

for k in range(n):
    for i in range(n):
        for j in range(n):
            if z[i][k] + z[k][j] < z[i][j]:
                z[i][j] = z[i][k] + z[k][j]

res = 0
mn = 10**10 + 1
for i in range(n):
    mx = max(z[i])
    if mx < mn:
        mn = mx
        res = i + 1

print(res)
