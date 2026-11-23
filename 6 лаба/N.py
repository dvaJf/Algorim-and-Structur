n = int(input())

z = []
for x in range(n + 1):
    z.append([])

for i in range(1, n + 1):
    a = int(input())
    z[i].append(a)
    z[a].append(i)

z1 = [False] * (n + 1)
c = 0

for i in range(1, n + 1):
    if not z1[i]:
        c += 1
        q = [i]
        z1[i] = True
        while q:
            v = q.pop(0)
            for x in z[v]:
                if not z1[x]:
                    z1[x] = True
                    q.append(x)

print(c)
