n, m = map(int, input().split())

z = [[] for x in range(n + 1)]
for x in range(m):
    a, b = map(int, input().split())
    z[a].append(b)
    z[b].append(a)

z1 = [False] * (n + 1)
st = [1]
z1[1] = True
c = 0

while st:
    v = st.pop()
    c += 1
    for x in z[v]:
        if not z1[x]:
            z1[x] = True
            st.append(x)

if c == n and m == n - 1:
    print("YES")
else:
    print("NO")
