---
tags:
  - Translated
e_maxx_link: second_best_mst
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/second_best_mst.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Cây khung nhỏ nhất tốt thứ hai

Một Cây khung Nhỏ nhất $T$ là một cây cho đồ thị $G$ cho trước nối trên tất cả các đỉnh của đồ thị cho trước và có tổng trọng số các cạnh là tối thiểu, trong số tất cả các cây khung có thể.
Một MST tốt thứ hai $T'$ là một cây khung, có tổng trọng số các cạnh nhỏ thứ hai, trong số tất cả các cây khung có thể của đồ thị $G$.

## Nhận xét

Gọi $T$ là Cây khung Nhỏ nhất của một đồ thị $G$.
Có thể nhận thấy rằng, Cây khung Nhỏ nhất tốt thứ hai khác với $T$ chỉ bởi một phép thay thế cạnh. (Đối với chứng minh của phát biểu này, tham khảo bài 23-1 [tại đây](http://www-bcf.usc.edu/~shanghua/teaching/Spring2010/public_html/files/HW2_Solutions_A.pdf)).

Vậy ta cần tìm một cạnh $e_{new}$ không nằm trong $T$, và thay nó bằng một cạnh trong $T$ (gọi nó là $e_{old}$) sao cho đồ thị mới $T' = (T \cup \{e_{new}\}) \setminus \{e_{old}\}$ là một cây khung và hiệu trọng số ($e_{new} - e_{old}$) là tối thiểu.


## Dùng thuật toán Kruskal

Ta có thể dùng thuật toán Kruskal để tìm MST trước, sau đó chỉ cần thử xóa một cạnh duy nhất khỏi nó và thay bằng một cạnh khác.

1. Sắp xếp các cạnh trong $O(E \log E)$, sau đó tìm MST bằng Kruskal trong $O(E)$.
2. Với mỗi cạnh trong MST (ta sẽ có $V-1$ cạnh trong đó) tạm thời loại nó khỏi danh sách cạnh để nó không thể được chọn.
3. Sau đó, lại thử tìm MST trong $O(E)$ bằng các cạnh còn lại.
4. Làm điều này cho tất cả các cạnh trong MST, và lấy kết quả tốt nhất trong tất cả.

Lưu ý: ta không cần sắp xếp lại các cạnh cho Bước 3.

Vậy, độ phức tạp thời gian tổng sẽ là $O(E \log V + E + V E)$ = $O(V E)$.


## Mô hình hóa thành bài toán Tổ tiên Chung Gần nhất (LCA)

Trong cách tiếp cận trước ta đã thử tất cả các khả năng xóa một cạnh của MST.
Ở đây ta sẽ làm chính xác điều ngược lại.
Ta thử thêm mọi cạnh chưa nằm trong MST.

1. Sắp xếp các cạnh trong $O(E \log E)$, sau đó tìm MST bằng Kruskal trong $O(E)$.
2. Với mỗi cạnh $e$ chưa nằm trong MST, tạm thời thêm nó vào MST, tạo ra một chu trình. Chu trình sẽ đi qua LCA.
3. Tìm cạnh $k$ có trọng số lớn nhất trong chu trình mà không bằng $e$, bằng cách theo các đỉnh cha của các đỉnh của cạnh $e$, lên đến LCA.
4. Xóa $k$ tạm thời, tạo ra một cây khung mới.
5. Tính hiệu trọng số $\delta = weight(e) - weight(k)$, và ghi nhớ nó cùng với cạnh đã thay đổi.
6. Lặp lại bước 2 cho tất cả các cạnh khác, và trả về cây khung có hiệu trọng số nhỏ nhất so với MST.

Độ phức tạp thời gian của thuật toán phụ thuộc vào cách ta tính các $k$, là các cạnh trọng số lớn nhất ở bước 2 của thuật toán này.
Một cách tính chúng hiệu quả trong $O(E \log V)$ là chuyển bài toán thành bài toán Tổ tiên Chung Gần nhất (LCA).

Ta sẽ tiền xử lý LCA bằng cách lấy gốc MST và cũng tính các trọng số cạnh tối đa cho mỗi đỉnh trên các đường đi đến các tổ tiên của chúng.
Điều này có thể được thực hiện bằng cách dùng [Binary Lifting](lca_binary_lifting.md) cho LCA.

Độ phức tạp thời gian cuối cùng của cách tiếp cận này là $O(E \log V)$.

Ví dụ:

<div style="text-align: center;">
  <img src="second_best_mst_1.png" alt="MST">
  <img src="second_best_mst_2.png" alt="MST tốt thứ hai">
  <br />

*Trong hình bên trái là MST và bên phải là MST tốt thứ hai.*
</div>

Trong đồ thị cho trước, giả sử ta lấy gốc MST tại đỉnh xanh ở trên cùng, và sau đó chạy thuật toán của ta bằng cách bắt đầu chọn các cạnh không nằm trong MST.
Gọi cạnh được chọn đầu tiên là cạnh $(u, v)$ với trọng số 36.
Thêm cạnh này vào cây tạo thành một chu trình 36 - 7 - 2 - 34.

Bây giờ ta sẽ tìm cạnh có trọng số lớn nhất trong chu trình này bằng cách tìm $\text{LCA}(u, v) = p$.
Ta tính cạnh có trọng số lớn nhất trên các đường đi từ $u$ đến $p$ và từ $v$ đến $p$.
Lưu ý: $\text{LCA}(u, v)$ cũng có thể bằng $u$ hoặc $v$ trong một số trường hợp.
Trong ví dụ này ta sẽ thu được cạnh có trọng số 34 là trọng số cạnh lớn nhất trong chu trình.
Bằng cách xóa cạnh ta thu được một cây khung mới, có hiệu trọng số chỉ là 2.

Sau khi làm điều này cũng với tất cả các cạnh khác không thuộc MST ban đầu, ta có thể thấy rằng cây khung này cũng là cây khung tốt thứ hai tổng thể.
Chọn cạnh có trọng số 14 sẽ tăng trọng số của cây thêm 7, chọn cạnh có trọng số 27 tăng nó thêm 14, chọn cạnh có trọng số 28 tăng nó thêm 21, và chọn cạnh có trọng số 39 sẽ tăng cây thêm 5.

## Cài đặt
```cpp
struct edge {
    int s, e, w, id;
    bool operator<(const struct edge& other) { return w < other.w; }
};
typedef struct edge Edge;

const int N = 2e5 + 5;
long long res = 0, ans = 1e18;
int n, m, a, b, w, id, l = 21;
vector<Edge> edges;
vector<int> h(N, 0), parent(N, -1), size(N, 0), present(N, 0);
vector<vector<pair<int, int>>> adj(N), dp(N, vector<pair<int, int>>(l));
vector<vector<int>> up(N, vector<int>(l, -1));

pair<int, int> combine(pair<int, int> a, pair<int, int> b) {
    vector<int> v = {a.first, a.second, b.first, b.second};
    int topTwo = -3, topOne = -2;
    for (int c : v) {
        if (c > topOne) {
            topTwo = topOne;
            topOne = c;
        } else if (c > topTwo && c < topOne) {
            topTwo = c;
        }
    }
    return {topOne, topTwo};
}

void dfs(int u, int par, int d) {
    h[u] = 1 + h[par];
    up[u][0] = par;
    dp[u][0] = {d, -1};
    for (auto v : adj[u]) {
        if (v.first != par) {
            dfs(v.first, u, v.second);
        }
    }
}

pair<int, int> lca(int u, int v) {
    pair<int, int> ans = {-2, -3};
    if (h[u] < h[v]) {
        swap(u, v);
    }
    for (int i = l - 1; i >= 0; i--) {
        if (h[u] - h[v] >= (1 << i)) {
            ans = combine(ans, dp[u][i]);
            u = up[u][i];
        }
    }
    if (u == v) {
        return ans;
    }
    for (int i = l - 1; i >= 0; i--) {
        if (up[u][i] != -1 && up[v][i] != -1 && up[u][i] != up[v][i]) {
            ans = combine(ans, combine(dp[u][i], dp[v][i]));
            u = up[u][i];
            v = up[v][i];
        }
    }
    ans = combine(ans, combine(dp[u][0], dp[v][0]));
    return ans;
}

int main(void) {
    cin >> n >> m;
    for (int i = 1; i <= n; i++) {
        parent[i] = i;
        size[i] = 1;
    }
    for (int i = 1; i <= m; i++) {
        cin >> a >> b >> w; // 1-indexed
        edges.push_back({a, b, w, i - 1});
    }
    sort(edges.begin(), edges.end());
    for (int i = 0; i <= m - 1; i++) {
        a = edges[i].s;
        b = edges[i].e;
        w = edges[i].w;
        id = edges[i].id;
        if (unite_set(a, b)) { 
            adj[a].emplace_back(b, w);
            adj[b].emplace_back(a, w);
            present[id] = 1;
            res += w;
        }
    }
    dfs(1, 0, 0);
    for (int i = 1; i <= l - 1; i++) {
        for (int j = 1; j <= n; ++j) {
            if (up[j][i - 1] != -1) {
                int v = up[j][i - 1];
                up[j][i] = up[v][i - 1];
                dp[j][i] = combine(dp[j][i - 1], dp[v][i - 1]);
            }
        }
    }
    for (int i = 0; i <= m - 1; i++) {
        id = edges[i].id;
        w = edges[i].w;
        if (!present[id]) {
            auto rem = lca(edges[i].s, edges[i].e);
            if (rem.first != w) {
                if (ans > res + w - rem.first) {
                    ans = res + w - rem.first;
                }
            } else if (rem.second != -1) {
                if (ans > res + w - rem.second) {
                    ans = res + w - rem.second;
                }
            }
        }
    }
    cout << ans << "\n";
    return 0;
}
```

## Tài liệu tham khảo

1. Competitive Programming-3, by Steven Halim
2. [web.mit.edu](http://web.mit.edu/6.263/www/quiz1-f05-sol.pdf)

## Bài tập
* [Codeforces - Minimum spanning tree for each edge](https://codeforces.com/problemset/problem/609/E)
