import sys
import heapq

n, m = map(int, input().split())
if n == 1:
    print(10000000)
    sys.exit()

z = [[] for x in range(n + 1)]
ws = {0}
for x in range(m):
    u, v, t, w = map(int, input().split())
    if w >= 3000000 and t <= 1440:
        z[u].append((w, t, v))
        z[v].append((w, t, u))
        c = (w - 3000000) // 100
        if c > 10000000:
            c = 10000000
        ws.add(c)

for u in range(1, n + 1):
    if len(z[u]) > 1:
        z[u].sort(reverse=True)

ws = sorted(ws)
heappop = heapq.heappop
heappush = heapq.heappush

l = 0
r = len(ws) - 1
res = 0
while l <= r:
    mid = (l + r) // 2
    w1 = 3000000 + 100 * ws[mid]
    z1 = [1441] * (n + 1)
    z1[1] = 0
    h = [(0, 1)]
    ok = False
    while h:
        d, u = heappop(h)
        if d > z1[u]:
            continue
        if u == n:
            ok = True
            break
        for w, t, v in z[u]:
            if w < w1:
                break
            nd = d + t
            if nd < z1[v]:
                z1[v] = nd
                heappush(h, (nd, v))

    if ok:
        res = ws[mid]
        l = mid + 1
    else:
        r = mid - 1

print(res)
