import sys
sys.setrecursionlimit(200000)

a, b = map(int, input().split())
z = {i: [] for i in range(1, a + 1)}

for x in range(b):
    q, w = map(int, input().split())

    z[q].append(w)
    z[w].append(q)
z2 = {}
for x in range(a):
    z2[x+1] = False
c1 = 0


def dfs(c):
    global z, c1, z3
    if z2[c] == True:
        return
    c1 += 1
    z2[c] = True
    z3.append(c)
    if c in z:
        for x in z[c]:
            if z2[x] == False:
                dfs(x)


z4 = []
z1 = []
for x in z2:
    c1 = 0
    z3 = []
    dfs(x)
    if c1 != 0:
        z4.append(z3)
        z1.append(c1)
print(len(z1))
for x in range(len(z1)):
    print(z1[x])
    print(*z4[x])
