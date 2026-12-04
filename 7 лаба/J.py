import heapq

n, k = map(int, input().split())

z = []
for x in range(n + 1):
    z.append([])

for x in range(k):
    u, v, w = map(int, input().split())
    z[u].append((v, w))
    z[v].append((u, w))

a, b = map(int, input().split())

z1 = [10**12] * (n + 1)
z1[a] = 0
h = [(0, a)]

while h:
    d, u = heapq.heappop(h)
    if d > z1[u]:
        continue
    if u == b:
        break
    for v, w in z[u]:
        if d + w < z1[v]:
            z1[v] = d + w
            heapq.heappush(h, (z1[v], v))

if z1[b] == 10**12:
    print(-1)
else:
    print(z1[b])
