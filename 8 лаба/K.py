n = int(input())
s = input() 

t = s + ' ' + s[::-1]
m = len(t)

z = [0] * m
l = 0
r = -1

for i in range(1, m):
    if i <= r:
        if z[i - l] < r - i + 1:
            z[i] = z[i - l]
        else:
            z[i] = r - i + 1

    while i + z[i] < m and t[z[i]] == t[i + z[i]]:
        z[i] += 1

    if i + z[i] - 1 > r:
        l = i
        r = i + z[i] - 1

ans = []
for i in range(1, n + 1):
    ans.append(z[2 * n + 1 - i])

print(*ans)