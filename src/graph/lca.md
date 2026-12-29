---
title: Tổ tiên chung gần nhất - $O(\sqrt{N})$ và $O(\log N)$ với tiền xử lý $O(N)$
tags:
  - Translated
e_maxx_link: lca
---
# Tổ tiên chung gần nhất - $O(\sqrt{N})$ và $O(\log N)$ với tiền xử lý $O(N)$ { #lowest-common-ancestor-osqrtn-and-olog-n-with-on-preprocessing }

Cho một cây $G$. Cho các truy vấn có dạng $(v_1, v_2)$, với mỗi truy vấn ta cần tìm tổ tiên chung gần nhất (hay tổ tiên chung ít nhất), tức là một đỉnh $v$ nằm trên đường đi từ gốc đến $v_1$ và đường đi từ gốc đến $v_2$, và đỉnh đó phải là đỉnh thấp nhất. Nói cách khác, đỉnh $v$ mong muốn là tổ tiên dưới cùng của $v_1$ và $v_2$. Hiển nhiên, tổ tiên chung gần nhất của chúng nằm trên một đường đi ngắn nhất từ $v_1$ và $v_2$. Ngoài ra, nếu $v_1$ là tổ tiên của $v_2$, thì $v_1$ là tổ tiên chung gần nhất của chúng.

### Ý tưởng của thuật toán { #the-idea-of-the-algorithm }

Trước khi trả lời các truy vấn, ta cần **tiền xử lý** cây.
Ta thực hiện một lượt duyệt [DFS](depth-first-search.md) bắt đầu từ gốc và xây dựng một danh sách $\text{euler}$ lưu thứ tự các đỉnh mà ta thăm (một đỉnh được thêm vào danh sách khi ta lần đầu thăm nó, và sau khi các lượt DFS quay về từ các con của nó).
Đây còn được gọi là một Euler tour của cây.
Rõ ràng kích thước của danh sách này sẽ là $O(N)$.
Ta cũng cần xây dựng một mảng $\text{first}[0..N-1]$ lưu với mỗi đỉnh $i$ lần xuất hiện đầu tiên của nó trong $\text{euler}$.
Tức là, vị trí đầu tiên trong $\text{euler}$ sao cho $\text{euler}[\text{first}[i]] = i$.
Đồng thời bằng DFS ta cũng có thể tìm chiều cao của mỗi nút (khoảng cách từ gốc đến nó) và lưu nó trong mảng $\text{height}[0..N-1]$.

Vậy làm sao ta có thể trả lời các truy vấn bằng Euler tour và hai mảng bổ sung?
Giả sử truy vấn là một cặp $v_1$ và $v_2$.
Xét các đỉnh mà ta thăm trong Euler tour giữa lần thăm đầu tiên của $v_1$ và lần thăm đầu tiên của $v_2$.
Dễ thấy rằng, $\text{LCA}(v_1, v_2)$ là đỉnh có chiều cao thấp nhất trên đường đi này.
Ta đã nhận ra, rằng LCA phải là một phần của đường đi ngắn nhất giữa $v_1$ và $v_2$.
Rõ ràng nó cũng phải là đỉnh có chiều cao nhỏ nhất.
Và trong Euler tour, về cơ bản ta dùng đường đi ngắn nhất, ngoại trừ việc ta còn thăm thêm tất cả các cây con mà ta gặp trên đường đi.
Nhưng tất cả các đỉnh trong các cây con này đều thấp hơn trong cây so với LCA và do đó có chiều cao lớn hơn.
Vậy $\text{LCA}(v_1, v_2)$ có thể được xác định duy nhất bằng cách tìm đỉnh có chiều cao nhỏ nhất trong Euler tour giữa $\text{first}(v_1)$ và $\text{first}(v_2)$.

Hãy minh họa ý tưởng này.
Xét đồ thị sau và Euler tour tương ứng với các chiều cao:
<div style="text-align: center;">
  <img src="LCA_Euler.png" alt="LCA_Euler_Tour">
</div>

$$\begin{array}{|l|c|c|c|c|c|c|c|c|c|c|c|c|c|}
\hline
\text{Vertices:}   & 1 & 2 & 5 & 2 & 6 & 2 & 1 & 3 & 1 & 4 & 7 & 4 & 1 \\ \hline
\text{Heights:} & 1 & 2 & 3 & 2 & 3 & 2 & 1 & 2 & 1 & 2 & 3 & 2 & 1 \\ \hline
\end{array}$$

Lượt tour bắt đầu tại đỉnh $6$ và kết thúc tại $4$, ta thăm các đỉnh $[6, 2, 1, 3, 1, 4]$.
Trong các đỉnh đó, đỉnh $1$ có chiều cao thấp nhất, do đó $\text{LCA(6, 4) = 1}$.

Tóm lại:
để trả lời một truy vấn, ta chỉ cần **tìm đỉnh có chiều cao nhỏ nhất** trong mảng $\text{euler}$ trên khoảng từ $\text{first}[v_1]$ đến $\text{first}[v_2]$.
Như vậy, **bài toán LCA được quy về bài toán RMQ** (bài toán tìm giá trị nhỏ nhất trong một khoảng).

Sử dụng [Sqrt-Decomposition](../data_structures/sqrt_decomposition.md), có thể thu được lời giải trả lời mỗi truy vấn trong $O(\sqrt{N})$ với tiền xử lý trong thời gian $O(N)$.

Sử dụng một [Cây đoạn](../data_structures/segment_tree.md), ta có thể trả lời mỗi truy vấn trong $O(\log N)$ với tiền xử lý trong thời gian $O(N)$.

Vì hầu như sẽ không bao giờ có cập nhật nào đối với các giá trị đã lưu, một [Sparse Table](../data_structures/sparse-table.md) có thể là lựa chọn tốt hơn, cho phép trả lời truy vấn trong $O(1)$ với thời gian xây dựng $O(N\log N)$.

### Cài đặt { #implementation }

Trong cài đặt thuật toán LCA sau đây, một Cây đoạn được sử dụng.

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

## Bài tập { #practice-problems }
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
 * [UVA 11354 - Bond](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2339)
 * [SPOJ - Query on a tree II](http://www.spoj.com/problems/QTREE2/)
 * [Codeforces - Best Edge Weight](http://codeforces.com/contest/828/problem/F)
 * [Codeforces - Misha, Grisha and Underground](http://codeforces.com/contest/832/problem/D)
 * [SPOJ - Nlogonian Tickets](http://www.spoj.com/problems/NTICKETS/)
 * [Codeforces - Rowena Rawenclaws Diadem](http://codeforces.com/contest/855/problem/D)
