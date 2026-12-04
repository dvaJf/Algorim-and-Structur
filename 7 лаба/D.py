import heapq

n = int(input())
a = list(map(int, input().split()))
m = int(input())

z = []
for x in range(n + 1):
    z.append([])

for x in range(m):
    u, v = map(int, input().split())
    z[u].append((v, a[u - 1]))
    z[v].append((u, a[v - 1]))

z1 = [10**10] * (n + 1)
z1[1] = 0
h = [(0, 1)]

while h:
    d, u = heapq.heappop(h)
    if d > z1[u]:
        continue
    for v, w in z[u]:
        if d + w < z1[v]:
            z1[v] = d + w
            heapq.heappush(h, (z1[v], v))

if z1[n] == 10**10:
    print(-1)
else:
    print(z1[n])
