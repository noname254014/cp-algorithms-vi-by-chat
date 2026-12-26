---
tags:
  - Translated
e_maxx_link: lca_linear_offline
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/lca_tarjan.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Tổ tiên chung gần nhất — Thuật toán ngoại tuyến của Tarjan

Ta có một cây $G$ với $n$ nút và $m$ truy vấn có dạng $(u, v)$.
Với mỗi truy vấn $(u, v)$, ta muốn tìm tổ tiên chung gần nhất của các đỉnh $u$ và $v$, tức là nút là tổ tiên của cả $u$ và $v$ và có độ sâu lớn nhất trong cây.
Nút $v$ cũng là tổ tiên của chính nó, nên LCA cũng có thể là một trong hai nút.

Trong bài viết này ta sẽ giải bài toán một cách ngoại tuyến (offline), tức là ta giả sử tất cả các truy vấn được biết trước, và do đó trả lời các truy vấn theo bất kỳ thứ tự nào ta muốn.
Thuật toán sau cho phép trả lời tất cả $m$ truy vấn trong tổng thời gian $O(n + m)$, tức là với $m$ đủ lớn thì $O(1)$ cho mỗi truy vấn.

## Thuật toán

Thuật toán được đặt theo tên Robert Tarjan, người đã phát hiện ra nó năm 1979 và cũng đóng góp nhiều kết quả khác cho cấu trúc dữ liệu [Disjoint Set Union](../data_structures/disjoint_set_union.md), cấu trúc sẽ được sử dụng nhiều trong thuật toán này.

Thuật toán trả lời tất cả các truy vấn chỉ bằng một lần duyệt DFS của cây.
Cụ thể, truy vấn $(u, v)$ được trả lời tại nút $u$, nếu nút $v$ đã được thăm trước đó, hoặc ngược lại.

Vậy giả sử ta đang ở nút $v$, đã thực hiện các lời gọi DFS đệ quy, và cũng đã thăm nút thứ hai $u$ của truy vấn $(u, v)$.
Hãy học cách tìm LCA của hai nút này.

Lưu ý rằng $\text{LCA}(u, v)$ hoặc là nút $v$ hoặc là một trong các tổ tiên của nó.
Vậy ta cần tìm nút thấp nhất trong số các tổ tiên của $v$ (kể cả $v$), mà nút $u$ là con cháu của nó.
Cũng lưu ý rằng với một $v$ cố định, các nút đã thăm của cây chia thành một tập hợp các tập rời nhau.
Mỗi tổ tiên $p$ của nút $v$ có tập riêng của mình chứa nút này và tất cả các cây con có gốc tại những con của nó không nằm trên đường đi từ $v$ đến gốc cây.
Tập chứa nút $u$ quyết định $\text{LCA}(u, v)$:
LCA là phần tử đại diện của tập, cụ thể là nút nằm trên đường đi giữa $v$ và gốc của cây.

Ta chỉ cần học cách duy trì hiệu quả tất cả các tập này.
Cho mục đích này ta áp dụng cấu trúc dữ liệu DSU.
Để có thể áp dụng Union by rank, ta lưu phần tử đại diện thực sự (giá trị nằm trên đường đi giữa $v$ và gốc cây) của mỗi tập trong mảng `ancestor`.

Hãy bàn về cài đặt của DFS.
Giả sử ta đang thăm nút $v$.
Ta đặt nút vào một tập mới trong DSU, `ancestor[v] = v`.
Như thường lệ, ta xử lý tất cả các con của $v$.
Để làm điều này, trước tiên ta phải gọi DFS đệ quy từ nút đó, rồi gộp nút này cùng toàn bộ cây con của nó vào tập của $v$.
Điều này có thể thực hiện bằng hàm `union_sets` và phép gán sau `ancestor[find_set(v)] = v` (điều này cần thiết, vì `union_sets` có thể thay đổi phần tử đại diện của tập).

Cuối cùng, sau khi xử lý tất cả các con, ta có thể trả lời tất cả các truy vấn có dạng $(u, v)$ mà $u$ đã được thăm.
Đáp án của truy vấn, tức LCA của $u$ và $v$, sẽ là nút `ancestor[find_set(u)]`.
Dễ thấy rằng một truy vấn chỉ được trả lời đúng một lần.

Hãy xác định độ phức tạp thời gian của thuật toán này.
Thứ nhất, ta có $O(n)$ do DFS.
Thứ hai, ta có các lời gọi hàm `union_sets` xảy ra $n$ lần, cũng cho $O(n)$.
Và thứ ba, ta có các lời gọi `find_set` cho mỗi truy vấn, cho $O(m)$.
Như vậy tổng độ phức tạp thời gian là $O(n + m)$, nghĩa là với $m$ đủ lớn điều này tương ứng với $O(1)$ cho việc trả lời một truy vấn.

## Cài đặt

Dưới đây là cài đặt thuật toán này.
Phần cài đặt DSU không được đưa vào, vì nó có thể được dùng mà không cần thay đổi nào.

```cpp
vector<vector<int>> adj;
vector<vector<int>> queries;
vector<int> ancestor;
vector<bool> visited;

void dfs(int v)
{
    visited[v] = true;
    ancestor[v] = v;
    for (int u : adj[v]) {
        if (!visited[u]) {
            dfs(u);
            union_sets(v, u);
            ancestor[find_set(v)] = v;
        }
    }
    for (int other_node : queries[v]) {
        if (visited[other_node])
            cout << "LCA of " << v << " and " << other_node
                 << " is " << ancestor[find_set(other_node)] << ".\n";
    }
}

void compute_LCAs() {
    // initialize n, adj and DSU
    // for (each query (u, v)) {
    //    queries[u].push_back(v);
    //    queries[v].push_back(u);
    // }

    ancestor.resize(n);
    visited.assign(n, false);
    dfs(0);
}
```
