#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int n, k;
    if (!(std::cin >> n >> k)) return 0;

    std::vector<std::vector<int>> adjacency(n + 1);
    for (int i = 1; i < n; ++i) {
        int a, b;
        std::cin >> a >> b;
        adjacency[a].push_back(b);
        adjacency[b].push_back(a);
    }

    std::vector<int> parent(n + 1, 0);
    std::vector<int> order;
    order.reserve(n);
    order.push_back(1);
    for (int i = 0; i < n; ++i) {
        const int u = order[i];
        for (int v : adjacency[u]) {
            if (v == parent[u]) continue;
            parent[v] = u;
            order.push_back(v);
        }
    }

    std::vector<int> subtree_size(n + 1, 1);
    std::vector<int> largest_component(n + 1, 0);
    // Reverse traversal processes every child before its parent.
    for (int i = n - 1; i >= 0; --i) {
        const int u = order[i];
        largest_component[u] = std::max(largest_component[u], n - subtree_size[u]);
        if (parent[u] != 0) {
            const int p = parent[u];
            subtree_size[p] += subtree_size[u];
            largest_component[p] = std::max(largest_component[p], subtree_size[u]);
        }
    }

    bool found = false;
    for (int u = n; u >= 1; --u) {
        if (largest_component[u] <= k) {
            if (found) std::cout << ' ';
            std::cout << u;
            found = true;
        }
    }
    if (!found) std::cout << "None";
    std::cout << '\n';
}
