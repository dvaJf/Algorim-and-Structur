n = int(input())

z = []
for x in range(n):
    r = list(map(int, input().split()))
    z.append(r)

for k in range(n):
    for i in range(n):
        for j in range(n):
            if z[i][k] == 1 and z[k][j] == 1:
                z[i][j] = 1

for x in range(n):
    print(*z[x])
