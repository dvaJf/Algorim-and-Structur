s = input().strip()
n = len(s)
d = [0] * n
l = 0
r = -1
for i in range(n):
    if i > r:
        k = 1
    else:
        k = d[l + r - i]
        if k > r - i + 1:
            k = r - i + 1
    while i - k >= 0 and i + k < n and s[i - k] == s[i + k]:
        k += 1
    d[i] = k
    if i + k - 1 > r:
        l = i - k + 1
        r = i + k - 1

ans = []
for x in d:
    ans.append(str(2 * x - 1))
print(' '.join(ans))