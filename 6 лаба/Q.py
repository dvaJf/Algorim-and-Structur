n, m = map(int, input().split())

z = []
for x in range(n):
    r = list(map(int, input().split()))
    z.append(r)

z1 = []
for x in range(n):
    r = [False] * m
    z1.append(r)

q = [(0, 0, 0)]
z1[0][0] = True

x3 = [-1, 1, 0, 0]
y3 = [0, 0, -1, 1]

res = -1
while q:
    x, y, d = q.pop(0)
    for i in range(4):
        x4 = x
        y4 = y
        while True:
            x1 = x4 + x3[i]
            y1 = y4 + y3[i]
            if not (0 <= x1 < n and 0 <= y1 < m) or z[x1][y1] == 1:
                break
            x4 = x1
            y4 = y1
            if z[x4][y4] == 2:
                res = d + 1
                break
        if res != -1:
            break
        if not z1[x4][y4]:
            z1[x4][y4] = True
            q.append((x4, y4, d + 1))
    if res != -1:
        break

print(res)
