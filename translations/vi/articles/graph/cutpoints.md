---
title: Tìm các điểm khớp trong đồ thị trong $O(N+M)$
tags:
  - Translated
e_maxx_link: cutpoints
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/cutpoints.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Tìm các điểm khớp trong đồ thị trong $O(N+M)$

Cho một đồ thị vô hướng. Điểm khớp (articulation point, hay còn gọi là đỉnh cắt) được định nghĩa là một đỉnh mà khi bị xóa cùng với các cạnh liên quan, làm đồ thị bị mất liên thông (hay chính xác hơn, làm tăng số thành phần liên thông của đồ thị). Bài toán là tìm tất cả các điểm khớp trong đồ thị đã cho.

Thuật toán được mô tả ở đây dựa trên [tìm kiếm theo chiều sâu](depth-first-search.md) và có độ phức tạp $O(N+M)$, trong đó $N$ là số đỉnh và $M$ là số cạnh của đồ thị.

## Thuật toán

Chọn một đỉnh bất kỳ của đồ thị $root$ và chạy [tìm kiếm theo chiều sâu](depth-first-search.md) từ nó. Lưu ý sự kiện sau (dễ chứng minh):

- Giả sử ta đang trong DFS, duyệt qua các cạnh bắt đầu từ đỉnh $v\ne root$.
Nếu cạnh hiện tại $(v, to)$ là cạnh mà không đỉnh nào trong số $to$ hoặc các con cháu của nó trong cây duyệt DFS có cạnh quay ngược đến bất kỳ tổ tiên nào của $v$, thì $v$ là một điểm khớp. Ngược lại, $v$ không phải điểm khớp.

- Xét trường hợp còn lại với $v=root$.
Đỉnh này sẽ là điểm khớp khi và chỉ khi nó có nhiều hơn một con trong cây DFS.

Bây giờ ta phải học cách kiểm tra sự kiện này cho mỗi đỉnh một cách hiệu quả. Ta sẽ dùng “thời điểm vào nút” được tính bởi tìm kiếm theo chiều sâu.

Vậy, gọi $tin[v]$ là thời điểm vào của nút $v$. Ta giới thiệu mảng $low[v]$ cho phép ta kiểm tra sự kiện cho mỗi đỉnh $v$. $low[v]$ là giá trị nhỏ nhất trong số $tin[v]$, các thời điểm vào $tin[p]$ của mỗi nút $p$ được nối với nút $v$ bởi một cạnh quay ngược $(v, p)$, và các giá trị $low[to]$ của mỗi đỉnh $to$ là con cháu trực tiếp của $v$ trong cây DFS:

$$low[v] = \min \begin{cases} tin[v] \\ tin[p] &\text{ với mọi }p\text{ sao cho }(v, p)\text{ là một cạnh quay ngược} \\ low[to]& \text{ với mọi }to\text{ sao cho }(v, to)\text{ là một cạnh cây} \end{cases}$$

Bây giờ, tồn tại một cạnh quay ngược từ đỉnh $v$ hoặc một trong các con cháu của nó đến một trong các tổ tiên của nó khi và chỉ khi đỉnh $v$ có một con $to$ sao cho $low[to] < tin[v]$. Nếu $low[to] = tin[v]$, cạnh quay ngược đi thẳng đến $v$, ngược lại nó đi đến một trong các tổ tiên của $v$.

Vì vậy, đỉnh $v$ trong cây DFS là điểm khớp khi và chỉ khi $low[to] \geq tin[v]$.

## Cài đặt

Cài đặt cần phân biệt ba trường hợp: khi ta đi xuống cạnh trong cây DFS, khi ta tìm thấy một cạnh quay ngược đến tổ tiên của đỉnh, và khi ta quay về cha của đỉnh. Đây là các trường hợp:

- $visited[to] = false$ — cạnh là một phần của cây DFS;
- $visited[to] = true$ && $to \neq parent$ — cạnh là cạnh quay ngược đến một trong các tổ tiên;
- $to = parent$ — cạnh quay lại cha trong cây DFS.

Để cài đặt điều này, ta cần một hàm tìm kiếm theo chiều sâu nhận đỉnh cha của nút hiện tại.

```cpp
int n; // number of nodes
vector<vector<int>> adj; // adjacency list of graph

vector<bool> visited;
vector<int> tin, low;
int timer;
 
void dfs(int v, int p = -1) {
    visited[v] = true;
    tin[v] = low[v] = timer++;
    int children=0;
    for (int to : adj[v]) {
        if (to == p) continue;
        if (visited[to]) {
            low[v] = min(low[v], tin[to]);
        } else {
            dfs(to, v);
            low[v] = min(low[v], low[to]);
            if (low[to] >= tin[v] && p!=-1)
                IS_CUTPOINT(v);
            ++children;
        }
    }
    if(p == -1 && children > 1)
        IS_CUTPOINT(v);
}
 
void find_cutpoints() {
    timer = 0;
    visited.assign(n, false);
    tin.assign(n, -1);
    low.assign(n, -1);
    for (int i = 0; i < n; ++i) {
        if (!visited[i])
            dfs (i);
    }
}
```

Hàm chính là `find_cutpoints`; nó thực hiện khởi tạo cần thiết và bắt đầu tìm kiếm theo chiều sâu trong mỗi thành phần liên thông của đồ thị.

Hàm `IS_CUTPOINT(a)` là một hàm nào đó sẽ xử lý sự kiện đỉnh $a$ là điểm khớp, ví dụ, in nó ra (Lưu ý rằng hàm này có thể được gọi nhiều lần cho một đỉnh).

## Bài tập

- [UVA #10199 "Tourist Guide"](http://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=13&page=show_problem&problem=1140) [độ khó: thấp]
- [UVA #315 "Network"](http://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=5&page=show_problem&problem=251) [độ khó: thấp]
- [SPOJ - Submerging Islands](http://www.spoj.com/problems/SUBMERGE/)
- [Codeforces - Cutting Figure](https://codeforces.com/problemset/problem/193/A)
