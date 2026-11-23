n = int(input())
x1, y1 = map(int, input().split())
x2, y2 = map(int, input().split())

z = []
for x in range(n + 1):
    r = []
    for y in range(n + 1):
        r.append([False, -1])
    z.append(r)

q = [(x1, y1)]
z[x1][y1][0] = True

x3 = [-2, -2, -1, -1, 1, 1, 2, 2]
y3 = [-1, 1, -2, 2, -2, 2, -1, 1]

while q:
    x, y = q.pop(0)
    if x == x2 and y == y2:
        break
    for i in range(8):
        x4 = x + x3[i]
        y4 = y + y3[i]
        if 1 <= x4 <= n and 1 <= y4 <= n and not z[x4][y4][0]:
            z[x4][y4][0] = True
            z[x4][y4][1] = (x, y)
            q.append((x4, y4))

z1 = []
c = (x2, y2)
while c != -1:
    z1.append(c)
    c = z[c[0]][c[1]][1]

z1 = z1[::-1]
print(len(z1) - 1)
for x, y in z1:
    print(x, y)
