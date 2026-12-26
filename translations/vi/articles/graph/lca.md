---
title: Tổ tiên chung gần nhất — $O(\sqrt{N})$ và $O(\log N)$ với tiền xử lý $O(N)$
tags:
  - Translated
e_maxx_link: lca
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/lca.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Tổ tiên chung gần nhất — $O(\sqrt{N})$ và $O(\log N)$ với tiền xử lý $O(N)$

Cho một cây $G$. Cho các truy vấn có dạng $(v_1, v_2)$, với mỗi truy vấn bạn cần tìm tổ tiên chung gần nhất (hay còn gọi là tổ tiên chung thấp nhất), tức là một đỉnh $v$ nằm trên đường đi từ gốc đến $v_1$ và đường đi từ gốc đến $v_2$, và đỉnh đó phải là thấp nhất. Nói cách khác, đỉnh mong muốn $v$ là tổ tiên thấp nhất của $v_1$ và $v_2$. Rõ ràng tổ tiên chung gần nhất của chúng nằm trên một đường đi ngắn nhất từ $v_1$ và $v_2$. Ngoài ra, nếu $v_1$ là tổ tiên của $v_2$, $v_1$ chính là tổ tiên chung gần nhất của chúng.

### Ý tưởng của thuật toán

Trước khi trả lời các truy vấn, ta cần **tiền xử lý** cây.
Ta thực hiện một lần duyệt [DFS](depth-first-search.md) bắt đầu từ gốc và dựng một danh sách $\text{euler}$ lưu thứ tự các đỉnh mà ta thăm (một đỉnh được thêm vào danh sách khi ta thăm nó lần đầu, và sau khi DFS quay về từ các con của nó).
Đây cũng được gọi là tour Euler của cây.
Rõ ràng kích thước của danh sách này sẽ là $O(N)$.
Ta cũng cần dựng một mảng $\text{first}[0..N-1]$ lưu cho mỗi đỉnh $i$ vị trí xuất hiện đầu tiên của nó trong $\text{euler}$.
Tức là, vị trí đầu tiên trong $\text{euler}$ sao cho $\text{euler}[\text{first}[i]] = i$.
Đồng thời, bằng DFS ta cũng có thể tìm chiều cao của mỗi nút (khoảng cách từ gốc đến nó) và lưu nó trong mảng $\text{height}[0..N-1]$.

Vậy làm sao ta có thể trả lời các truy vấn bằng tour Euler và hai mảng bổ sung này?
Giả sử truy vấn là cặp $v_1$ và $v_2$.
Xét các đỉnh mà ta thăm trong tour Euler giữa lần thăm đầu tiên của $v_1$ và lần thăm đầu tiên của $v_2$.
Dễ thấy rằng $\text{LCA}(v_1, v_2)$ là đỉnh có chiều cao nhỏ nhất trên đường đi này.
Ta đã nhận thấy, LCA phải là một phần của đường đi ngắn nhất giữa $v_1$ và $v_2$.
Rõ ràng nó cũng phải là đỉnh có chiều cao nhỏ nhất.
Và trong tour Euler, về cơ bản ta đang dùng đường đi ngắn nhất, ngoại trừ việc ta còn thăm thêm tất cả các cây con mà ta gặp trên đường đi.
Nhưng tất cả các đỉnh trong các cây con này thấp hơn trong cây so với LCA và do đó có chiều cao lớn hơn.
Vậy $\text{LCA}(v_1, v_2)$ có thể được xác định duy nhất bằng cách tìm đỉnh có chiều cao nhỏ nhất trong tour Euler giữa $\text{first}(v_1)$ và $\text{first}(v_2)$.

Hãy minh họa ý tưởng này.
Xét đồ thị sau và tour Euler cùng các chiều cao tương ứng:
<div style="text-align: center;">
  <img src="LCA_Euler.png" alt="LCA_Euler_Tour">
</div>

$$\begin{array}{|l|c|c|c|c|c|c|c|c|c|c|c|c|c|}
\hline
\text{Vertices:}   & 1 & 2 & 5 & 2 & 6 & 2 & 1 & 3 & 1 & 4 & 7 & 4 & 1 \\ \hline
\text{Heights:} & 1 & 2 & 3 & 2 & 3 & 2 & 1 & 2 & 1 & 2 & 3 & 2 & 1 \\ \hline
\end{array}$$

Tour bắt đầu từ đỉnh $6$ và kết thúc tại $4$ đi qua các đỉnh $[6, 2, 1, 3, 1, 4]$.
Trong số các đỉnh đó, đỉnh $1$ có chiều cao nhỏ nhất, do đó $\text{LCA(6, 4) = 1}$.

Tóm lại:
để trả lời một truy vấn, ta chỉ cần **tìm đỉnh có chiều cao nhỏ nhất** trong mảng $\text{euler}$ trên đoạn từ $\text{first}[v_1]$ đến $\text{first}[v_2]$.
Như vậy, **bài toán LCA được quy về bài toán RMQ** (bài toán tìm giá trị nhỏ nhất trên một đoạn).

Sử dụng [Phân rã căn bậc hai](../data_structures/sqrt_decomposition.md), có thể thu được lời giải trả lời mỗi truy vấn trong $O(\sqrt{N})$ với tiền xử lý trong thời gian $O(N)$.

Sử dụng [Cây đoạn](../data_structures/segment_tree.md), bạn có thể trả lời mỗi truy vấn trong $O(\log N)$ với tiền xử lý trong thời gian $O(N)$.

Vì hầu như sẽ không bao giờ có cập nhật nào cho các giá trị đã lưu, [Bảng thưa](../data_structures/sparse-table.md) có thể là lựa chọn tốt hơn, cho phép trả lời truy vấn trong $O(1)$ với thời gian dựng $O(N\log N)$.

### Cài đặt

Trong cài đặt sau của thuật toán LCA, một Cây đoạn được sử dụng.

```{.cpp file=lca}
struct LCA {
    vector<int> height, euler, first, segtree;
    vector<bool> visited;
    int n;

    LCA(vector<vector<int>> &adj, int root = 0) {
        n = adj.size();
        height.resize(n);
        first.resize(n);
        euler.reserve(n * 2);
        visited.assign(n, false);
        dfs(adj, root);
        int m = euler.size();
        segtree.resize(m * 4);
        build(1, 0, m - 1);
    }

    void dfs(vector<vector<int>> &adj, int node, int h = 0) {
        visited[node] = true;
        height[node] = h;
        first[node] = euler.size();
        euler.push_back(node);
        for (auto to : adj[node]) {
            if (!visited[to]) {
                dfs(adj, to, h + 1);
                euler.push_back(node);
            }
        }
    }

    void build(int node, int b, int e) {
        if (b == e) {
            segtree[node] = euler[b];
        } else {
            int mid = (b + e) / 2;
            build(node << 1, b, mid);
            build(node << 1 | 1, mid + 1, e);
            int l = segtree[node << 1], r = segtree[node << 1 | 1];
            segtree[node] = (height[l] < height[r]) ? l : r;
        }
    }

    int query(int node, int b, int e, int L, int R) {
        if (b > R || e < L)
            return -1;
        if (b >= L && e <= R)
            return segtree[node];
        int mid = (b + e) >> 1;

        int left = query(node << 1, b, mid, L, R);
        int right = query(node << 1 | 1, mid + 1, e, L, R);
        if (left == -1) return right;
        if (right == -1) return left;
        return height[left] < height[right] ? left : right;
    }

    int lca(int u, int v) {
        int left = first[u], right = first[v];
        if (left > right)
            swap(left, right);
        return query(1, 0, euler.size() - 1, left, right);
    }
};

```

## Bài tập
 - [SPOJ: LCA](http://www.spoj.com/problems/LCA/)
 - [SPOJ: DISQUERY](http://www.spoj.com/problems/DISQUERY/)
 - [TIMUS: 1471. Distance in the Tree](http://acm.timus.ru/problem.aspx?space=1&num=1471)
 - [CODEFORCES: Design Tutorial: Inverse the Problem](http://codeforces.com/problemset/problem/472/D)
 - [CODECHEF: Lowest Common Ancestor](https://www.codechef.com/problems/TALCA)
 * [SPOJ - Lowest Common Ancestor](http://www.spoj.com/problems/LCASQ/)
 * [SPOJ - Ada and Orange Tree](http://www.spoj.com/problems/ADAORANG/)
 * [DevSkill - Motoku (archived)](http://web.archive.org/web/20200922005503/https://devskill.com/CodingProblems/ViewProblem/141)
 * [UVA 12655 - Trucks](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=4384)
 * [Codechef - Pishty and Tree](https://www.codechef.com/problems/PSHTTR)
 * [UVA - 12533 - Joining Couples](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=441&page=show_problem&problem=3978)
 * [Codechef - So close yet So Far](https://www.codechef.com/problems/CLOSEFAR)
 * [Codeforces - Drivers Dissatisfaction](http://codeforces.com/contest/733/problem/F)
 * [UVA 11354 - Bond](https://uva.onlinejudge.org/index.php?option=onlinejudge&Itemid=8&page=show_problem&problem=2339)
 * [SPOJ - Query on a tree II](http://www.spoj.com/problems/QTREE2/)
 * [Codeforces - Best Edge Weight](http://codeforces.com/contest/828/problem/F)
 * [Codeforces - Misha, Grisha and Underground](http://codeforces.com/contest/832/problem/D)
 * [SPOJ - Nlogonian Tickets](http://www.spoj.com/problems/NTICKETS/)
 * [Codeforces - Rowena Rawenclaws Diadem](http://codeforces.com/contest/855/problem/D)
