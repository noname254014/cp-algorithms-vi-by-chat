---
tags:
  - Translated
e_maxx_link: bipartite_checking
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/bipartite-check.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Kiểm tra một đồ thị có phải là đồ thị hai phía hay không

Đồ thị hai phía (bipartite) là đồ thị mà các đỉnh của nó có thể chia thành hai tập rời nhau sao cho mỗi cạnh nối hai đỉnh thuộc hai tập khác nhau (tức là không có cạnh nào nối hai đỉnh cùng tập). Hai tập này thường được gọi là hai phía.

Cho một đồ thị vô hướng. Hãy kiểm tra xem nó có phải đồ thị hai phía không, và nếu đúng, hãy xuất ra hai phía của nó.

## Thuật toán

Có một định lý khẳng định rằng một đồ thị là hai phía nếu và chỉ nếu tất cả các chu trình của nó đều có độ dài chẵn. Tuy nhiên, trong thực hành sẽ tiện hơn khi dùng một phát biểu khác tương đương của định nghĩa: một đồ thị là hai phía nếu và chỉ nếu nó có thể tô hai màu.

Ta dùng một chuỗi các [tìm kiếm theo chiều rộng](breadth-first-search.md), bắt đầu từ mỗi đỉnh chưa được thăm. Trong mỗi lần tìm kiếm, gán đỉnh mà ta bắt đầu cho phía 1. Mỗi khi ta thăm một đỉnh kề chưa được thăm của một đỉnh đã được gán cho một phía, ta gán nó cho phía còn lại. Khi ta cố đi đến một đỉnh kề của một đỉnh đã được gán phía mà đỉnh đó đã được thăm, ta kiểm tra xem nó đã được gán cho phía còn lại chưa; nếu nó được gán cho cùng phía, ta kết luận đồ thị không phải hai phía. Khi đã thăm hết tất cả các đỉnh và gán chúng vào các phía thành công, ta biết đồ thị là hai phía và đã dựng được phép chia hai phía của nó.

## Cài đặt

```cpp
int n;
vector<vector<int>> adj;

vector<int> side(n, -1);
bool is_bipartite = true;
queue<int> q;
for (int st = 0; st < n; ++st) {
    if (side[st] == -1) {
        q.push(st);
        side[st] = 0;
        while (!q.empty()) {
            int v = q.front();
            q.pop();
            for (int u : adj[v]) {
                if (side[u] == -1) {
                    side[u] = side[v] ^ 1;
                    q.push(u);
                } else {
                    is_bipartite &= side[u] != side[v];
                }
            }
        }
    }
}

cout << (is_bipartite ? "YES" : "NO") << endl;
```

### Bài tập:

- [SPOJ - BUGLIFE](http://www.spoj.com/problems/BUGLIFE/)
- [Codeforces - Beautiful Graph](https://codeforces.com/contest/1093/problem/D)
- [Codeforces - Graph Without Long Directed Paths](https://codeforces.com/contest/1144/problem/F)
- [Codeforces - String Coloring (easy version)](https://codeforces.com/contest/1296/problem/E1)
- [CSES : Building Teams](https://cses.fi/problemset/task/1668)
- [Codeforces - Alternating Path](https://codeforces.com/contest/2204/problem/D)
