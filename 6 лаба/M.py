n, m = map(int, input().split())

z = []
for x in range(n + 1):
    z.append([])

for x in range(m):
    a, b = map(int, input().split())
    z[a].append(b)
    z[b].append(a)

z1 = []
for x in range(n + 1):
    z1.append(0)

f = True
for i in range(1, n + 1):
    if z1[i] == 0:
        z1[i] = 1
        q = [i]
        while q:
            v = q.pop(0)
            for x in z[v]:
                if z1[x] == 0:
                    if z1[v] == 1:
                        z1[x] = 2
                    else:
                        z1[x] = 1
                    q.append(x)
                elif z1[x] == z1[v]:
                    f = False
                    break
            if not f:
                break
    if not f:
        break

if f:
    print("YES")
    res = []
    for i in range(1, n + 1):
        if z1[i] == 1:
            res.append(i)
    print(*res)
else:
    print("NO")
