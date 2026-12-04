n = int(input())

z = []
for x in range(n):
    r = list(map(int, input().split()))
    z.append(r)

for k in range(n):
    for i in range(n):
        for j in range(n):
            if z[i][k] + z[k][j] < z[i][j]:
                z[i][j] = z[i][k] + z[k][j]

f = False
for i in range(n):
    if z[i][i] < 0:
        f = True
        break

if f:
    print(-1)
else:
    res = 10**10
    for i in range(n):
        for j in range(n):
            if i != j and z[i][j] < res:
                res = z[i][j]
    print(res)
