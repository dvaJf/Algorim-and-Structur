s = input()
n = len(s)
z = [0] * n
for i in range(1, n):
    j = z[i - 1]
    while j > 0 and s[i] != s[j]:
        j = z[j - 1]
    if s[i] == s[j]:
        j += 1
    z[i] = j

p = n - z[-1]
if n % p == 0:
    print(n // p)
else:
    print(1)
