m, n = map(int, input().split())

z = []
for x in range(m):
    r = list(input().strip())
    z.append(r)

x3 = [-1, 1, 0, 0]
y3 = [0, 0, -1, 1]

res = 0
for i in range(m):
    for j in range(n):
        if z[i][j] == '#':
            res += 1
            z[i][j] = '.'
            q = [(i, j)]
            while q:
                x, y = q.pop(0)
                for k in range(4):
                    x4 = x + x3[k]
                    y4 = y + y3[k]
                    if 0 <= x4 < m and 0 <= y4 < n and z[x4][y4] == '#':
                        z[x4][y4] = '.'
                        q.append((x4, y4))

print(res)
