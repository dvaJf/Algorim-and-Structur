a = int(input())
z = []
for x in range(a):
    r = list(map(int, input().split()))
    z.append([r, False, -1])
x1, x2 = map(int, input().split())

q = [x1]
z[x1 - 1][1] = True

while q:
    b = q.pop(0)
    if b == x2:
        break
    for x in range(a):
        if z[b - 1][0][x] == 1 and z[x][1] == False:
            z[x][1] = True
            z[x][2] = b
            q.append(x + 1)

z1 = []
if z[x2 - 1][1] == False:
    print(-1)
else:
    c = x2
    while c != -1:
        z1.append(c)
        c = z[c - 1][2]
    z1 = z1[::-1]
    print(len(z1) - 1)
    if len(z1) > 1:
        print(*z1)  
