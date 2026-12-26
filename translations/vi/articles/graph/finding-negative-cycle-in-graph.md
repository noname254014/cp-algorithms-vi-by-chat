---
tags:
  - Translated
e_maxx_link: negative_cycle
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/finding-negative-cycle-in-graph.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Tìm chu trình âm trong đồ thị

Cho một đồ thị có hướng có trọng số $G$ với $N$ đỉnh và $M$ cạnh. Hãy tìm bất kỳ chu trình nào có trọng số âm trong nó, nếu tồn tại chu trình như vậy.

Ở một cách phát biểu khác của bài toán, bạn phải tìm tất cả các cặp đỉnh có đường đi với trọng số nhỏ tùy ý giữa chúng.

Sẽ thuận tiện khi dùng các thuật toán khác nhau để giải hai biến thể của bài toán này, nên ta sẽ bàn cả hai ở đây.

## Sử dụng thuật toán Bellman-Ford

Thuật toán Bellman-Ford cho phép bạn kiểm tra xem đồ thị có tồn tại chu trình trọng số âm hay không, và nếu có, tìm một trong các chu trình đó.

Chi tiết thuật toán được mô tả trong bài về thuật toán [Bellman-Ford](bellman_ford.md).
Ở đây ta chỉ mô tả ứng dụng của nó cho bài toán này.

Cài đặt chuẩn của Bellman-Ford tìm chu trình âm có thể đến được từ một đỉnh xuất phát $v$ nào đó; tuy nhiên, thuật toán có thể được sửa đổi để chỉ tìm bất kỳ chu trình âm nào trong đồ thị.
Để làm điều này, ta cần đặt tất cả các khoảng cách $d[i]$ bằng không thay vì vô cực — như thể ta đang tìm đường đi ngắn nhất từ tất cả các đỉnh đồng thời; tính đúng đắn của việc phát hiện chu trình âm không bị ảnh hưởng.

Thực hiện $N$ vòng lặp của thuật toán Bellman-Ford. Nếu không có thay đổi nào ở vòng lặp cuối, thì đồ thị không có chu trình trọng số âm. Ngược lại, lấy một đỉnh mà khoảng cách đến nó đã thay đổi, và đi từ nó qua các tổ tiên của nó cho đến khi tìm được chu trình. Chu trình này sẽ là chu trình trọng số âm mong muốn.

### Cài đặt

```cpp
struct Edge {
    int a, b, cost;
};
 
int n;
vector<Edge> edges;
const int INF = 1000000000;
 
void solve() {
    vector<int> d(n, 0);
    vector<int> p(n, -1);
    int x;
 
    for (int i = 0; i < n; ++i) {
        x = -1;
        for (Edge e : edges) {
            if (d[e.a] + e.cost < d[e.b]) {
                d[e.b] = max(-INF, d[e.a] + e.cost);
                p[e.b] = e.a;
                x = e.b;
            }
        }
    }
 
    if (x == -1) {
        cout << "No negative cycle found.";
    } else {
        for (int i = 0; i < n; ++i)
            x = p[x];
 
        vector<int> cycle;
        for (int v = x;; v = p[v]) {
            cycle.push_back(v);
            if (v == x && cycle.size() > 1)
                break;
        }
        reverse(cycle.begin(), cycle.end());
 
        cout << "Negative cycle: ";
        for (int v : cycle)
            cout << v << ' ';
        cout << endl;
    }
}
```

## Sử dụng thuật toán Floyd-Warshall

Thuật toán Floyd-Warshall cho phép giải biến thể thứ hai của bài toán — tìm tất cả các cặp đỉnh $(i, j)$ không có đường đi ngắn nhất giữa chúng (tức là tồn tại đường đi có trọng số nhỏ tùy ý).

Lại một lần nữa, chi tiết có thể tìm thấy trong bài [Floyd-Warshall](all-pair-shortest-path-floyd-warshall.md), và ở đây ta chỉ mô tả ứng dụng của nó.

Chạy thuật toán Floyd-Warshall trên đồ thị.
Ban đầu $d[v][v] = 0$ cho mỗi $v$.
Nhưng sau khi chạy thuật toán, $d[v][v]$ sẽ nhỏ hơn $0$ nếu tồn tại đường đi có độ dài âm từ $v$ đến $v$.
Ta có thể dùng điều này để cũng tìm tất cả các cặp đỉnh không có đường đi ngắn nhất giữa chúng.
Ta duyệt qua tất cả các cặp đỉnh $(i, j)$ và với mỗi cặp ta kiểm tra xem chúng có đường đi ngắn nhất giữa chúng hay không.
Để làm điều này, thử tất cả các khả năng cho một đỉnh trung gian $t$.
$(i, j)$ không có đường đi ngắn nhất nếu một trong các đỉnh trung gian $t$ có $d[t][t] < 0$ (tức là $t$ là một phần của chu trình trọng số âm), $t$ có thể đến được từ $i$ và $j$ có thể đến được từ $t$.
Khi đó đường đi từ $i$ đến $j$ có thể có trọng số nhỏ tùy ý.
Ta sẽ ký hiệu điều này bằng `-INF`.

### Cài đặt

```cpp
for (int i = 0; i < n; ++i) {
    for (int j = 0; j < n; ++j) {
        for (int t = 0; t < n; ++t) {
            if (d[i][t] < INF && d[t][t] < 0 && d[t][j] < INF)
                d[i][j] = - INF; 
        }
    }
}
```

## Bài tập

- [UVA: Wormholes](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=499)
- [SPOJ: Alice in Amsterdam, I mean Wonderland](http://www.spoj.com/problems/UCV2013B/)
- [SPOJ: Johnsons Algorithm](http://www.spoj.com/problems/JHNSN/)
