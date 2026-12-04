#include <iostream>
#include <vector>
#include <queue>
#include <utility>

using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, k;
    cin >> n >> k;

    vector<vector<pair<int, int>>> z(n + 1);
    for (int i = 0; i < k; ++i) {
        int u, v, w;
        cin >> u >> v >> w;
        z[u].push_back({v, w});
        z[v].push_back({u, w});
    }

    int a, b;
    cin >> a >> b;

    const long long INF = 1e18;
    vector<long long> z1(n + 1, INF);
    z1[a] = 0;

    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<pair<long long, int>>> h;
    h.push({0, a});

    while (!h.empty()) {
        auto [d, u] = h.top();
        h.pop();
        if (d > z1[u]) continue;
        if (u == b) break;
        for (auto [v, w] : z[u]) {
            if (d + w < z1[v]) {
                z1[v] = d + w;
                h.push({z1[v], v});
            }
        }
    }

    if (z1[b] == INF) {
        cout << -1 << "\n";
    } else {
        cout << z1[b] << "\n";
    }

    return 0;
}
