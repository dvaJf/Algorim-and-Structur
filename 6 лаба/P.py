n, m = map(int, input().split())

z = []
for x in range(n):
    r = list(map(int, input().split()))
    z.append(r)

q = [(0, 0)]
x3 = [-1, 1, 0, 0]
y3 = [0, 0, -1, 1]

while q:
    x, y = q.pop(0)
    if x == n - 1 and y == m - 1:
        break
    for i in range(4):
        x4 = x + x3[i]
        y4 = y + y3[i]
        if 0 <= x4 < n and 0 <= y4 < m:
            if z[x4][y4] == 0 and (x4 != 0 or y4 != 0):
                z[x4][y4] = z[x][y] + 1
                q.append((x4, y4))

if n == 1 and m == 1:
    print(0)
elif z[n - 1][m - 1] == 0:
    print(-1)
else:
    print(z[n - 1][m - 1])
