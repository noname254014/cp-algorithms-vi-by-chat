---
tags:
  - Translated
e_maxx_link: mst_kruskal_with_dsu
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/mst_kruskal_with_dsu.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Cây khung nhỏ nhất — Kruskal với Disjoint Set Union

Để hiểu bài toán MST và thuật toán Kruskal, trước tiên xem [bài viết chính về thuật toán Kruskal](mst_kruskal.md).

Trong bài viết này ta sẽ xét cấu trúc dữ liệu ["Disjoint Set Union"](../data_structures/disjoint_set_union.md) để cài đặt thuật toán Kruskal, cho phép thuật toán đạt độ phức tạp thời gian $O(M \log N)$.

## Mô tả

Giống như phiên bản đơn giản của thuật toán Kruskal, ta sắp xếp tất cả các cạnh của đồ thị theo thứ tự không giảm của trọng số.
Sau đó đặt mỗi đỉnh vào một cây riêng (tức là tập riêng) thông qua các lời gọi hàm `make_set` — tổng cộng sẽ mất $O(N)$.
Ta duyệt qua tất cả các cạnh (theo thứ tự đã sắp xếp) và với mỗi cạnh xác định xem hai đầu có thuộc các cây khác nhau không (bằng hai lời gọi `find_set` mỗi lần trong $O(1)$).
Cuối cùng, ta cần thực hiện hợp nhất hai cây (tập), cho việc đó hàm `union_sets` của DSU sẽ được gọi — cũng trong $O(1)$.
Như vậy ta có tổng độ phức tạp thời gian là $O(M \log N + N + M)$ = $O(M \log N)$.

## Cài đặt

Dưới đây là cài đặt thuật toán Kruskal với Union by Rank.

```cpp
vector<int> parent, rank;

void make_set(int v) {
    parent[v] = v;
    rank[v] = 0;
}

int find_set(int v) {
    if (v == parent[v])
        return v;
    return parent[v] = find_set(parent[v]);
}

void union_sets(int a, int b) {
    a = find_set(a);
    b = find_set(b);
    if (a != b) {
        if (rank[a] < rank[b])
            swap(a, b);
        parent[b] = a;
        if (rank[a] == rank[b])
            rank[a]++;
    }
}

struct Edge {
    int u, v, weight;
    bool operator<(Edge const& other) {
        return weight < other.weight;
    }
};

int n;
vector<Edge> edges;

int cost = 0;
vector<Edge> result;
parent.resize(n);
rank.resize(n);
for (int i = 0; i < n; i++)
    make_set(i);

sort(edges.begin(), edges.end());

for (Edge e : edges) {
    if (find_set(e.u) != find_set(e.v)) {
        cost += e.weight;
        result.push_back(e);
        union_sets(e.u, e.v);
    }
}
```

Lưu ý: vì MST sẽ chứa đúng $N-1$ cạnh, ta có thể dừng vòng lặp `for` ngay khi đã tìm đủ số đó.

## Bài tập

Xem [bài viết chính về thuật toán Kruskal](mst_kruskal.md) để có danh sách bài tập về chủ đề này.
