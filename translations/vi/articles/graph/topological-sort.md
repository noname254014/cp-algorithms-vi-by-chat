---
tags:
  - Translated
e_maxx_link: topological_sort
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/topological-sort.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Sắp xếp topo

Cho một đồ thị có hướng với $n$ đỉnh và $m$ cạnh.
Bạn phải tìm một **thứ tự của các đỉnh**, sao cho mỗi cạnh đi từ đỉnh có chỉ số nhỏ hơn đến đỉnh có chỉ số lớn hơn.

Nói cách khác, bạn muốn tìm một hoán vị của các đỉnh (**thứ tự topo**) tương ứng với thứ tự được định nghĩa bởi tất cả các cạnh của đồ thị.

Dưới đây là một đồ thị cho trước cùng với thứ tự topo của nó:

<div style="text-align: center;">
  <img src="topological_1.png" alt="đồ thị có hướng ví dụ">
  <img src="topological_2.png" alt="một thứ tự topo">
</div>

Thứ tự topo có thể **không duy nhất** (ví dụ, nếu tồn tại ba đỉnh $a$, $b$, $c$ mà có đường đi từ $a$ đến $b$ và từ $a$ đến $c$ nhưng không có đường đi từ $b$ đến $c$ hoặc từ $c$ đến $b$).
Đồ thị ví dụ cũng có nhiều thứ tự topo, một thứ tự topo thứ hai là:
<div style="text-align: center;">
  <img src="topological_3.png" alt="thứ tự topo thứ hai">
</div>

Thứ tự topo có thể **không tồn tại**.
Nó chỉ tồn tại nếu đồ thị có hướng không chứa chu trình.
Nếu không, sẽ có mâu thuẫn: nếu có một chu trình chứa các đỉnh $a$ và $b$, thì $a$ phải có chỉ số nhỏ hơn $b$ (vì bạn có thể đến $b$ từ $a$) và cũng lớn hơn (vì bạn có thể đến $a$ từ $b$).
Thuật toán được mô tả trong bài viết này cũng cho thấy, bằng cách dựng, rằng mọi đồ thị có hướng không chu trình đều chứa ít nhất một thứ tự topo.

Một bài toán phổ biến mà sắp xếp topo xuất hiện là bài toán sau. Có $n$ biến với giá trị chưa biết. Với một số biến, ta biết biến này nhỏ hơn biến kia. Bạn phải kiểm tra xem các ràng buộc này có mâu thuẫn không, và nếu không, hãy xuất các biến theo thứ tự tăng dần (nếu có nhiều đáp án, xuất bất kỳ đáp án nào). Dễ nhận thấy rằng đây chính xác là bài toán tìm thứ tự topo của một đồ thị có $n$ đỉnh.

## Thuật toán

Để giải bài toán này, ta sẽ dùng [tìm kiếm theo chiều sâu](depth-first-search.md).

Giả sử đồ thị không chu trình. Tìm kiếm theo chiều sâu làm gì?

Khi bắt đầu từ một đỉnh $v$ nào đó, DFS cố duyệt qua tất cả các cạnh đi ra từ $v$.
Nó dừng lại ở các cạnh mà hai đầu mút đã được thăm trước đó, và duyệt qua các cạnh còn lại, tiếp tục đệ quy tại các đầu mút của chúng.

Như vậy, tại thời điểm hàm gọi $\text{dfs}(v)$ kết thúc, tất cả các đỉnh có thể đến được từ $v$ đều đã được tìm kiếm thăm, trực tiếp (qua một cạnh) hoặc gián tiếp.

Ta hãy thêm đỉnh $v$ vào một danh sách khi $\text{dfs}(v)$ kết thúc. Vì tất cả các đỉnh có thể đến được đã được thăm, chúng sẽ đã nằm trong danh sách khi ta thêm $v$.
Hãy làm điều này cho mọi đỉnh trong đồ thị, với một hoặc nhiều lần chạy tìm kiếm theo chiều sâu.
Với mọi cạnh có hướng $v \rightarrow u$ trong đồ thị, $u$ sẽ xuất hiện sớm hơn $v$ trong danh sách này, vì $u$ có thể đến được từ $v$.
Vậy nếu ta chỉ cần đánh nhãn các đỉnh trong danh sách này bằng $n-1, n-2, \dots, 1, 0$, ta đã tìm được thứ tự topo của đồ thị.
Nói cách khác, danh sách biểu diễn thứ tự topo ngược.

Các giải thích này cũng có thể được trình bày theo thuật ngữ thời điểm thoát của thuật toán DFS.
Thời điểm thoát của đỉnh $v$ là thời điểm hàm gọi $\text{dfs}(v)$ kết thúc (các thời điểm có thể được đánh số từ $0$ đến $n-1$).
Dễ hiểu rằng thời điểm thoát của bất kỳ đỉnh $v$ nào luôn lớn hơn thời điểm thoát của bất kỳ đỉnh nào có thể đến được từ nó (vì chúng được thăm trước lời gọi $\text{dfs}(v)$ hoặc trong lúc nó chạy). Vậy, thứ tự topo mong muốn là các đỉnh theo thứ tự giảm dần của thời điểm thoát.

## Cài đặt

Dưới đây là cài đặt giả sử đồ thị không chu trình, tức là thứ tự topo mong muốn tồn tại. Nếu cần, bạn có thể dễ dàng kiểm tra đồ thị có chu trình hay không, như mô tả trong bài về [tìm kiếm theo chiều sâu](depth-first-search.md).

```cpp
int n; // number of vertices
vector<vector<int>> adj; // adjacency list of graph
vector<bool> visited;
vector<int> ans;

void dfs(int v) {
    visited[v] = true;
    for (int u : adj[v]) {
        if (!visited[u]) {
            dfs(u);
        }
    }
    ans.push_back(v);
}

void topological_sort() {
    visited.assign(n, false);
    ans.clear();
    for (int i = 0; i < n; ++i) {
        if (!visited[i]) {
            dfs(i);
        }
    }
    reverse(ans.begin(), ans.end());
}
```

Hàm chính của lời giải là `topological_sort`, khởi tạo các biến của DFS, khởi chạy DFS và nhận đáp án trong vector `ans`. Đáng lưu ý rằng khi đồ thị có chu trình, kết quả của `topological_sort` vẫn có ý nghĩa ở một khía cạnh: nếu một đỉnh $u$ có thể đến được từ đỉnh $v$, nhưng ngược lại không được, thì đỉnh $v$ sẽ luôn đứng trước trong mảng kết quả. Tính chất này của cài đặt được dùng trong [thuật toán Kosaraju](./strongly-connected-components.md) để tách các thành phần liên thông mạnh và sắp xếp topo của chúng trong đồ thị có hướng có chu trình.

## Bài tập

- [SPOJ TOPOSORT - Topological Sorting [độ khó: dễ]](http://www.spoj.com/problems/TOPOSORT/)
- [UVA 10305 - Ordering Tasks [độ khó: dễ]](https://onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=1246)
- [UVA 124 - Following Orders [độ khó: dễ]](https://onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=60)
- [UVA 200 - Rare Order [độ khó: dễ]](https://onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=136)
- [Codeforces 510C - Fox and Names [độ khó: dễ]](http://codeforces.com/problemset/problem/510/C)
- [SPOJ RPLA - Answer the boss!](https://www.spoj.com/problems/RPLA/)
- [CSES - Course Schedule](https://cses.fi/problemset/task/1679)
- [CSES - Longest Flight Route](https://cses.fi/problemset/task/1680)
- [CSES - Game Routes](https://cses.fi/problemset/task/1681)
