n, m = map(int, input().split())

z = []
for x in range(n + 1):
    z.append([])

for x in range(m):
    a, b = map(int, input().split())
    z[a].append(b)
    z[b].append(a)

z1 = [False] * (n + 1)
q = [1]
z1[1] = True

res = []
while q:
    v = q.pop(0)
    for x in z[v]:
        if not z1[x]:
            z1[x] = True
            res.append((v, x))
            q.append(x)

for a, b in res:
    print(a, b)
