import heapq

n = int(input())
d, v = map(int, input().split())
r = int(input())

z = []
for x in range(n + 1):
    z.append([])

for x in range(r):
    a, t1, b, t2 = map(int, input().split())
    z[a].append((t1, b, t2))

z1 = [10**10] * (n + 1)
z1[d] = 0
h = [(0, d)]

while h:
    t, u = heapq.heappop(h)
    if t > z1[u]:
        continue
    if u == v:
        break
    for t1, to, t2 in z[u]:
        if t1 >= t and t2 < z1[to]:
            z1[to] = t2
            heapq.heappush(h, (t2, to))

if z1[v] == 10**10:
    print(-1)
else:
    print(z1[v])
