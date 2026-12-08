a = input()
b = input()
n = len(a)

za = [0] * n
za[0] = n
l = 0                   
r = 0
for i in range(1, n):
    if i <= r:
        if r - i + 1 < za[i - l]:
            za[i] = r - i + 1
        else:
            za[i] = za[i - l]
    while i + za[i] < n and a[za[i]] == a[i + za[i]]:
        za[i] += 1
    if i + za[i] - 1 > r:
        l = i
        r = i + za[i] - 1

zb = [0] * n
l = 0 
r = -1
for i in range(n):
    if i <= r:
        if r - i + 1 < za[i - l]:
            zb[i] = r - i + 1
        else:
            zb[i] = za[i - l]
    while i + zb[i] < n and a[zb[i]] == b[i + zb[i]]:
        zb[i] += 1
    if i + zb[i] - 1 > r:
        l = i
        r = i + zb[i] - 1

ans = n
for k in range(n):
    if zb[k] == n - k:
        ans = k
        break
print(ans)