import sys

rl = sys.stdin.buffer.readline
n, m, k = map(int, rl().split())

inf = -10**12
z = []
z1 = []
z2 = []
for x in range(n + 1):
    z.append([inf] * (n + 1))
    z1.append([-1] * (n + 1))
    z2.append([-1] * (n + 1))
    z[x][x] = 0

for i in range(1, m + 1):
    u, v, w = map(int, rl().split())
    if w > z[u][v]:
        z[u][v] = w
        z1[u][v] = v
        z2[u][v] = i

a = list(map(int, rl().split()))

for mid in range(1, n + 1):
    zm = z[mid]
    for i in range(1, n + 1):
        zim = z[i][mid]
        if zim == inf:
            continue
        zi = z[i]
        z1i = z1[i]
        z1im = z1i[mid]
        for j in range(1, n + 1):
            zmj = zm[j]
            if zmj != inf and zim + zmj > zi[j]:
                zi[j] = zim + zmj
                z1i[j] = z1im

cyc = [c for c in range(1, n + 1) if z[c][c] > 0]
f = False
if cyc:
    for p in range(k - 1):
        u, v = a[p], a[p + 1]
        zu = z[u]
        for c in cyc:
            if zu[c] != inf and z[c][v] != inf:
                f = True
                break
        if f:
            break

if f:
    print("infinitely kind")
else:
    res = []
    for p in range(k - 1):
        u, v = a[p], a[p + 1]
        c = u
        while c != v:
            nx = z1[c][v]
            res.append(z2[c][nx])
            c = nx
    print(len(res))
    print(*res)
