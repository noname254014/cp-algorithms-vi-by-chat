---
title: Tìm các cầu trong đồ thị trong $O(N+M)$
tags:
  - Translated
e_maxx_link: bridge_searching
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/bridge-searching.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Tìm các cầu trong đồ thị trong $O(N+M)$

Cho một đồ thị vô hướng. Cầu (bridge) được định nghĩa là một cạnh mà khi bị xóa, làm đồ thị mất liên thông (hay chính xác hơn, làm tăng số thành phần liên thông của đồ thị). Bài toán là tìm tất cả các cầu trong đồ thị đã cho.

Nói một cách không chính thức, bài toán được phát biểu như sau: cho một bản đồ các thành phố được nối bởi các con đường, hãy tìm tất cả các con đường “quan trọng”, tức là các con đường mà khi bị xóa sẽ khiến đường đi giữa một cặp thành phố nào đó biến mất.

Thuật toán được mô tả ở đây dựa trên [tìm kiếm theo chiều sâu](depth-first-search.md) và có độ phức tạp $O(N+M)$, trong đó $N$ là số đỉnh và $M$ là số cạnh của đồ thị.

Lưu ý rằng cũng có bài viết [Tìm cầu trực tuyến](bridge-searching-online.md) — khác với thuật toán ngoại tuyến được mô tả ở đây, thuật toán trực tuyến có thể duy trì danh sách tất cả các cầu trong một đồ thị thay đổi (giả sử loại thay đổi duy nhất là thêm cạnh mới).

## Thuật toán

Chọn một đỉnh bất kỳ của đồ thị $root$ và chạy [tìm kiếm theo chiều sâu](depth-first-search.md) từ nó. Lưu ý sự kiện sau (dễ chứng minh):

- Giả sử ta đang trong DFS, duyệt qua các cạnh bắt đầu từ đỉnh $v$. Cạnh hiện tại $(v, to)$ là cầu khi và chỉ khi không đỉnh nào trong số $to$ và các con cháu của nó trong cây duyệt DFS có cạnh quay ngược đến đỉnh $v$ hoặc bất kỳ tổ tiên nào của nó. Thật vậy, điều kiện này nghĩa là không có cách nào khác từ $v$ đến $to$ ngoài cạnh $(v, to)$.

Bây giờ ta phải học cách kiểm tra sự kiện này cho mỗi đỉnh một cách hiệu quả. Ta sẽ dùng “thời điểm vào nút” được tính bởi tìm kiếm theo chiều sâu.

Vậy, gọi $\mathtt{tin}[v]$ là thời điểm vào của nút $v$. Ta giới thiệu mảng $\mathtt{low}$ cho phép ta lưu thời điểm vào sớm nhất của nút được tìm thấy trong tìm kiếm DFS mà nút $v$ có thể đến được bằng một cạnh đơn từ chính nó hoặc các con cháu của nó. $\mathtt{low}[v]$ là giá trị nhỏ nhất trong số $\mathtt{tin}[v]$, các thời điểm vào $\mathtt{tin}[p]$ của mỗi nút $p$ được nối với nút $v$ bởi một cạnh quay ngược $(v, p)$ và các giá trị $\mathtt{low}[to]$ của mỗi đỉnh $to$ là con cháu trực tiếp của $v$ trong cây DFS:

$$\mathtt{low}[v] = \min \left\{ 
    \begin{array}{l}
    \mathtt{tin}[v] \\ 
    \mathtt{tin}[p]  &\text{ với mọi }p\text{ sao cho }(v, p)\text{ là một cạnh quay ngược} \\ 
    \mathtt{low}[to] &\text{ với mọi }to\text{ sao cho }(v, to)\text{ là một cạnh cây} 
    \end{array}
\right\}$$

Bây giờ, tồn tại một cạnh quay ngược từ đỉnh $v$ hoặc một trong các con cháu của nó đến một trong các tổ tiên của nó khi và chỉ khi đỉnh $v$ có một con $to$ sao cho $\mathtt{low}[to] \leq \mathtt{tin}[v]$. Nếu $\mathtt{low}[to] = \mathtt{tin}[v]$, cạnh quay ngược đi thẳng đến $v$, ngược lại nó đi đến một trong các tổ tiên của $v$.

Vì vậy, cạnh hiện tại $(v, to)$ trong cây DFS là cầu khi và chỉ khi $\mathtt{low}[to] > \mathtt{tin}[v]$.

## Cài đặt

Cài đặt cần phân biệt ba trường hợp: khi ta đi xuống cạnh trong cây DFS, khi ta tìm thấy một cạnh quay ngược đến tổ tiên của đỉnh, và khi ta quay về cha của đỉnh. Đây là các trường hợp:

- $\mathtt{visited}[to] = false$ — cạnh là một phần của cây DFS;
- $\mathtt{visited}[to] = true$ && $to \neq parent$ — cạnh là cạnh quay ngược đến một trong các tổ tiên;
- $to = parent$ — cạnh quay lại cha trong cây DFS.

Để cài đặt điều này, ta cần một hàm tìm kiếm theo chiều sâu nhận đỉnh cha của nút hiện tại.

Đối với trường hợp nhiều cạnh, ta cần cẩn thận khi bỏ qua cạnh từ cha. Để giải quyết vấn đề này, ta có thể thêm cờ `parent_skipped` đảm bảo ta chỉ bỏ qua cha một lần.

```{.cpp file=bridge_searching_offline}
void IS_BRIDGE(int v,int to); // some function to process the found bridge
int n; // number of nodes
vector<vector<int>> adj; // adjacency list of graph

vector<bool> visited;
vector<int> tin, low;
int timer;
 
void dfs(int v, int p = -1) {
    visited[v] = true;
    tin[v] = low[v] = timer++;
    bool parent_skipped = false;
    for (int to : adj[v]) {
        if (to == p && !parent_skipped) {
            parent_skipped = true;
            continue;
        }
        if (visited[to]) {
            low[v] = min(low[v], tin[to]);
        } else {
            dfs(to, v);
            low[v] = min(low[v], low[to]);
            if (low[to] > tin[v])
                IS_BRIDGE(v, to);
        }
    }
}
 
void find_bridges() {
    timer = 0;
    visited.assign(n, false);
    tin.assign(n, -1);
    low.assign(n, -1);
    for (int i = 0; i < n; ++i) {
        if (!visited[i])
            dfs(i);
    }
}
```

Hàm chính là `find_bridges`; nó thực hiện khởi tạo cần thiết và bắt đầu tìm kiếm theo chiều sâu trong mỗi thành phần liên thông của đồ thị.

Hàm `IS_BRIDGE(a, b)` là một hàm nào đó sẽ xử lý sự kiện cạnh $(a, b)$ là cầu, ví dụ, in nó ra.

Cờ `parent_skipped` giúp cài đặt này xử lý nhiều cạnh giữa một đỉnh và cha của nó: nó chỉ bỏ qua cạnh cây DFS dùng để vào đỉnh, trong khi một cạnh song song bổ sung được xử lý như một cạnh quay ngược. Ngoài ra, cũng có thể truyền cho `dfs` chỉ số của cạnh dùng để vào đỉnh thay vì đỉnh cha (và lưu chỉ số của tất cả các cạnh).

## Bài tập

- [UVA #796 "Critical Links"](http://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=737) [độ khó: thấp]
- [UVA #610 "Street Directions"](http://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=551) [độ khó: trung bình]
- [Case of the Computer Network (Codeforces Round #310 Div. 1 E)](http://codeforces.com/problemset/problem/555/E) [độ khó: khó]
* [UVA 12363 - Hedge Mazes](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=3785)
* [UVA 315 - Network](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=251)
* [GYM - Computer Network (J)](http://codeforces.com/gym/100114)
* [SPOJ - King Graffs Defense](http://www.spoj.com/problems/GRAFFDEF/)
* [SPOJ - Critical Edges](http://www.spoj.com/problems/EC_P/)
* [Codeforces - Break Up](http://codeforces.com/contest/700/problem/C)
* [Codeforces - Tourist Reform](http://codeforces.com/contest/732/problem/F)
* [Codeforces - Non-academic problem](https://codeforces.com/contest/1986/problem/F)
