#include <iostream>
#include <string>
#include <vector>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    string s;
    cin >> s;
    int n = s.size();

    vector<int> d(n);
    int l = 0;
    int r = -1;
    for (int i = 0; i < n; i++) {
        int k;
        if (i > r) {
            k = 1;
        } else {
            k = min(d[l + r - i], r - i + 1);
        }
        while (i - k >= 0 && i + k < n && s[i - k] == s[i + k]) {
            k++;
        }
        d[i] = k;
        if (i + k - 1 > r) {
            l = i - k + 1;
            r = i + k - 1;
        }
    }

    for (int i = 0; i < n; i++) {
        cout << 2 * d[i] - 1 << ' ';
    }
    cout << '\n';
    return 0;
}