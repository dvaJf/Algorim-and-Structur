import heapq

n, e = map(int, input().split())
m = int(input())

z = []
for x in range(n + 1):
    z.append([])

for x in range(m):
    a = list(map(int, input().split()))
    k = a[0]
    for i in range(1, 2 * k - 1, 2):
        s1, t1 = a[i], a[i + 1]
        s2, t2 = a[i + 2], a[i + 3]
        z[s1].append((t1, s2, t2))

z1 = [10**10] * (n + 1)
z1[1] = 0
h = [(0, 1)]

while h:
    t, u = heapq.heappop(h)
    if t > z1[u]:
        continue
    if u == e:
        break
    for t1, to, t2 in z[u]:
        if t1 >= t and t2 < z1[to]:
            z1[to] = t2
            heapq.heappush(h, (t2, to))

if z1[e] == 10**10:
    print(-1)
else:
    print(z1[e])
