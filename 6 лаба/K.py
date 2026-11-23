
n = int(input())
p = list(map(int, input().split()))

z = []
for i in range(n + 1):
    z.append([])

for i in range(n):
    if p[i] == 0:
        root = i + 1
    else:
        z[p[i]].append(i + 1)

tin = [0] * (n + 1)
tout = [0] * (n + 1)

st = [root]
c = 0

while st:
    v = st.pop()

    if v > 0:
        c += 1
        tin[v] = c
        st.append(-v)

        for x in z[v]:
            st.append(x)
    else:
        c += 1
        tout[-v] = c

m = int(input())

for i in range(m):
    a, b = map(int, input().split())

    if tin[a] < tin[b] and tout[a] > tout[b]:
        print(1)
    else:
        print(0)
