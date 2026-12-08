#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int n, m;
    std::cin >> n >> m;

    std::vector<int> a(n);
    for (int i = 0; i < n; ++i) {
        std::cin >> a[i];
    }

    int h = n / 2;
    std::vector<int> d2(h + 1, 0);
    int l = 0;
    int r = -1;

    for (int i = 1; i <= h; ++i) {
        int k;

        if (i > r) {
            k = 0;
        } else {
            k = d2[l + r - i + 1];
            if (k > r - i + 1) {
                k = r - i + 1;
            }
        }

        while (i - k - 1 >= 0 && i + k < n && a[i - k - 1] == a[i + k]) {
            ++k;
        }

        d2[i] = k;
        int r1 = i + k - 1;

        if (r1 > r) {
            l = i - k;
            r = r1;
        }
    }

    for (int i = h; i >= 1; --i) {
        if (d2[i] == i) {
            std::cout << n - i << ' ';
        }
    }

    std::cout << n << '\n';
}