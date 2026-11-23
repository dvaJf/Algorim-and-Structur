s1, s2 = input().split()

a = {'a': 0, 'b': 1, 'c': 2, 'd': 3, 'e': 4, 'f': 5, 'g': 6, 'h': 7}

x1 = a[s1[0]]
y1 = int(s1[1]) - 1

x2 = a[s2[0]]
y2 = int(s2[1]) - 1

z1 = []
z2 = []
for x in range(8):
    z1.append([-1] * 8)
    z2.append([-1] * 8)

x3 = [-2, -2, -1, -1, 1, 1, 2, 2]
y3 = [-1, 1, -2, 2, -2, 2, -1, 1]

q = [(x1, y1)]
z1[x1][y1] = 0
while q:
    x, y = q.pop(0)
    for i in range(8):
        x4 = x + x3[i]
        y4 = y + y3[i]
        if 0 <= x4 < 8 and 0 <= y4 < 8 and z1[x4][y4] == -1:
            z1[x4][y4] = z1[x][y] + 1
            q.append((x4, y4))

q = [(x2, y2)]
z2[x2][y2] = 0
while q:
    x, y = q.pop(0)
    for i in range(8):
        x4 = x + x3[i]
        y4 = y + y3[i]
        if 0 <= x4 < 8 and 0 <= y4 < 8 and z2[x4][y4] == -1:
            z2[x4][y4] = z2[x][y] + 1
            q.append((x4, y4))

res = 1000
for i in range(8):
    for j in range(8):
        if z1[i][j] != -1 and z1[i][j] == z2[i][j]:
            if z1[i][j] < res:
                res = z1[i][j]

if res == 1000:
    print(-1)
else:
    print(res)
