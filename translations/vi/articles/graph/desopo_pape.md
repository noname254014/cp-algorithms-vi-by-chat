---
tags:
  - Translated
e_maxx_link: levit_algorithm
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/desopo_pape.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Thuật toán D´Esopo-Pape

Cho một đồ thị có $n$ đỉnh và $m$ cạnh với các trọng số $w_i$ và một đỉnh xuất phát $v_0$.
Bài toán là tìm đường đi ngắn nhất từ đỉnh $v_0$ đến mọi đỉnh khác.

Thuật toán D´Esopo-Pape sẽ chạy nhanh hơn [thuật toán Dijkstra](dijkstra.md) và [thuật toán Bellman-Ford](bellman_ford.md) trong hầu hết các trường hợp, đồng thời cũng xử lý được các cạnh có trọng số âm.
Tuy nhiên không xử lý được các chu trình âm.

## Mô tả

Gọi mảng $d$ chứa độ dài các đường đi ngắn nhất, tức là $d_i$ là độ dài hiện tại của đường đi ngắn nhất từ đỉnh $v_0$ đến đỉnh $i$.
Ban đầu mảng này được điền bằng vô cực cho mọi đỉnh, trừ $d_{v_0} = 0$.
Sau khi thuật toán kết thúc, mảng này sẽ chứa các khoảng cách ngắn nhất.

Gọi mảng $p$ chứa các tổ tiên hiện tại, tức là $p_i$ là tổ tiên trực tiếp của đỉnh $i$ trên đường đi ngắn nhất hiện tại từ $v_0$ đến $i$.
Giống như mảng $d$, mảng $p$ thay đổi dần trong quá trình thuật toán và cuối cùng đạt giá trị cuối cùng của nó.

Bây giờ đến thuật toán.
Ở mỗi bước, ba tập đỉnh được duy trì:

- $M_0$ — các đỉnh mà khoảng cách đã được tính (mặc dù có thể chưa phải là khoảng cách cuối cùng)
- $M_1$ — các đỉnh mà khoảng cách đang được tính
- $M_2$ — các đỉnh mà khoảng cách chưa được tính

Các đỉnh trong tập $M_1$ được lưu trong một hàng đợi hai đầu (deque).

Ở mỗi bước của thuật toán, ta lấy một đỉnh từ tập $M_1$ (từ đầu hàng đợi).
Gọi $u$ là đỉnh được chọn.
Ta đưa đỉnh $u$ này vào tập $M_0$.
Sau đó ta duyệt qua tất cả các cạnh đi ra từ đỉnh này.
Gọi $v$ là đầu kia của cạnh hiện tại, và $w$ là trọng số của nó.

- Nếu $v$ thuộc $M_2$, thì $v$ được chèn vào tập $M_1$ bằng cách chèn nó vào cuối hàng đợi.
$d_v$ được đặt bằng $d_u + w$.
- Nếu $v$ thuộc $M_1$, thì ta thử cải thiện giá trị $d_v$: $d_v = \min(d_v, d_u + w)$.
Vì $v$ đã nằm trong $M_1$, ta không cần chèn nó vào $M_1$ và hàng đợi.
- Nếu $v$ thuộc $M_0$, và nếu $d_v$ có thể được cải thiện $d_v > d_u + w$, thì ta cải thiện $d_v$ và chèn đỉnh $v$ trở lại tập $M_1$, đặt nó ở đầu hàng đợi.

Và tất nhiên, với mỗi lần cập nhật trong mảng $d$ ta cũng phải cập nhật phần tử tương ứng trong mảng $p$.

## Cài đặt

Ta sẽ dùng mảng $m$ để lưu đỉnh nào hiện đang thuộc tập nào.

```{.cpp file=desopo_pape}
struct Edge {
    int to, w;
};

int n;
vector<vector<Edge>> adj;

const int INF = 1e9;

void shortest_paths(int v0, vector<int>& d, vector<int>& p) {
    d.assign(n, INF);
    d[v0] = 0;
    vector<int> m(n, 2);
    deque<int> q;
    q.push_back(v0);
    p.assign(n, -1);

    while (!q.empty()) {
        int u = q.front();
        q.pop_front();
        m[u] = 0;
        for (Edge e : adj[u]) {
            if (d[e.to] > d[u] + e.w) {
                d[e.to] = d[u] + e.w;
                p[e.to] = u;
                if (m[e.to] == 2) {
                    m[e.to] = 1;
                    q.push_back(e.to);
                } else if (m[e.to] == 0) {
                    m[e.to] = 1;
                    q.push_front(e.to);
                }
            }
        }
    }
}
```

## Độ phức tạp

Thuật toán thường chạy khá nhanh — trong hầu hết các trường hợp, thậm chí nhanh hơn thuật toán Dijkstra.
Tuy nhiên tồn tại các trường hợp mà thuật toán mất thời gian mũ, khiến nó không phù hợp trong trường hợp xấu nhất. Xem các thảo luận trên [Stack Overflow](https://stackoverflow.com/a/67642821) và [Codeforces](https://codeforces.com/blog/entry/3793) để tham khảo.
