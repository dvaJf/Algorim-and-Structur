n, s, t = map(int, input().split())

z = []
for x in range(n):
    r = list(map(int, input().split()))
    for i in range(n):
        if r[i] == -1:
            r[i] = 10**10
    z.append(r)

for k in range(n):
    for i in range(n):
        for j in range(n):
            if z[i][k] + z[k][j] < z[i][j]:
                z[i][j] = z[i][k] + z[k][j]

if z[s - 1][t - 1] == 10**10:
    print(-1)
else:
    print(z[s - 1][t - 1])
