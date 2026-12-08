t = input()
p = input()
n = len(t)
m = len(p)

last = [-1] * 128
pp = [0] * m
for i in range(m):
    c = ord(p[i])
    if last[c] != -1:
        pp[i] = i - last[c]
    last[c] = i

pi = [0] * m
for i in range(1, m):
    j = pi[i - 1]
    while j > 0:
        vi = pp[i] if pp[i] <= j else 0
        if vi == pp[j]:
            break
        j = pi[j - 1]
    vi = pp[i] if pp[i] <= j else 0
    if vi == pp[j]:
        j += 1
    pi[i] = j

last = [-1] * 128
pt = [0] * n
for i in range(n):
    c = ord(t[i])
    if last[c] != -1:
        pt[i] = i - last[c]
    last[c] = i

ans = []
j = 0
for i in range(n):
    while j > 0:
        vi = pt[i] if pt[i] <= j else 0
        if vi == pp[j]:
            break
        j = pi[j - 1]
    vi = pt[i] if pt[i] <= j else 0
    if vi == pp[j]:
        j += 1
    if j == m:
        ans.append(i - m + 2)
        j = pi[j - 1]

print(len(ans))
if ans:
    print(*ans)