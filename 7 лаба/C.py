n, s, f = map(int, input().split())

z = []
for x in range(n):
    r = list(map(int, input().split()))
    z.append(r)

z1 = [10**10] * n
z2 = [False] * n
p = [-1] * n
z1[s - 1] = 0

for x in range(n):
    u = -1
    for i in range(n):
        if not z2[i] and (u == -1 or z1[i] < z1[u]):
            u = i
    if u == -1 or z1[u] == 10**10:
        break
    z2[u] = True
    for v in range(n):
        if z[u][v] != -1 and z1[u] + z[u][v] < z1[v]:
            z1[v] = z1[u] + z[u][v]
            p[v] = u

if z1[f - 1] == 10**10:
    print(-1)
else:
    res = []
    c = f - 1
    while c != -1:
        res.append(c + 1)
        c = p[c]
    res = res[::-1]
    print(*res)
