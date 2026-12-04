import heapq

num = int(input())
inf = 2009000999 

for x in range(num):
    n, m = map(int, input().split())
    z = []
    for i in range(n):
        z.append([])
    for i in range(m):
        u, v, w = map(int, input().split())
        z[u].append((v, w))
        z[v].append((u, w))
    s = int(input())

    z1 = [inf] * n
    z1[s] = 0
    h = [(0, s)]

    while h:
        d, u = heapq.heappop(h)
        if d > z1[u]:
            continue
        for v, w in z[u]:
            if d + w < z1[v]:
                z1[v] = d + w
                heapq.heappush(h, (z1[v], v))

    print(*z1)
