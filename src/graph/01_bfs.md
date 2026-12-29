---
tags:
  - Original
---

# 0-1 BFS { #0-1-bfs }

Người ta đã biết rằng có thể tìm các đường đi ngắn nhất giữa một nguồn duy nhất và tất cả các đỉnh khác trong $O(|E|)$ bằng [tìm kiếm theo chiều rộng](breadth-first-search.md) trên một **đồ thị không trọng số**, tức là khoảng cách là số cạnh tối thiểu cần đi qua từ nguồn tới một đỉnh khác.
Ta cũng có thể diễn giải đồ thị như vậy như một đồ thị có trọng số, trong đó mọi cạnh có trọng số $1$.
Nếu không phải mọi cạnh trong đồ thị có cùng trọng số, thì ta cần một thuật toán tổng quát hơn, như [Dijkstra](dijkstra.md) chạy trong thời gian $O(|V|^2 + |E|)$ hoặc $O(|E| \log |V|)$.

Tuy nhiên nếu các trọng số bị ràng buộc chặt hơn, ta thường có thể làm tốt hơn.
Trong bài này ta minh họa cách dùng BFS để giải bài toán SSSP (đường đi ngắn nhất một nguồn) trong $O(|E|)$, nếu trọng số của mỗi cạnh là $0$ hoặc $1$.

## Thuật toán { #algorithm }

Ta có thể phát triển thuật toán bằng cách nghiên cứu kỹ thuật toán Dijkstra và nghĩ về các hệ quả mà đồ thị đặc biệt của ta hàm ý.
Dạng tổng quát của thuật toán Dijkstra là (ở đây một `set` được dùng cho hàng đợi ưu tiên):

```cpp
d.assign(n, INF);
d[s] = 0;
set<pair<int, int>> q;
q.insert({0, s});
while (!q.empty()) {
    int v = q.begin()->second;
    q.erase(q.begin());

    for (auto edge : adj[v]) {
        int u = edge.first;
        int w = edge.second;

        if (d[v] + w < d[u]) {
            q.erase({d[u], u});
            d[u] = d[v] + w;
            q.insert({d[u], u});
        }
    }
}
```

Ta có thể nhận thấy rằng hiệu giữa các khoảng cách từ nguồn `s` tới hai đỉnh khác trong hàng đợi chênh nhau tối đa một.
Đặc biệt, ta biết rằng $d[v] \le d[u] \le d[v] + 1$ với mỗi $u \in Q$.
Lý do là, ta chỉ thêm các đỉnh có khoảng cách bằng nhau hoặc cộng thêm một vào hàng đợi trong mỗi vòng lặp.
Giả sử tồn tại một $u$ trong hàng đợi với $d[u] - d[v] > 1$, thì $u$ phải đã được chèn vào hàng đợi qua một đỉnh khác $t$ với $d[t] \ge d[u] - 1 > d[v]$.
Tuy nhiên điều này bất khả thi, vì thuật toán Dijkstra duyệt các đỉnh theo thứ tự tăng dần.

Điều này nghĩa là, thứ tự của hàng đợi trông như sau:

$$Q = \underbrace{v}_{d[v]}, \dots, \underbrace{u}_{d[v]}, \underbrace{m}_{d[v]+1} \dots \underbrace{n}_{d[v]+1}$$

Cấu trúc này đơn giản đến mức ta không cần hàng đợi ưu tiên thực sự, tức là dùng cây nhị phân cân bằng sẽ là quá mức cần thiết.
Vì hàng đợi chỉ bao giờ chứa hai khoảng cách phân biệt, ta có thể giữ chúng trong hai vector riêng: $q_0$ cho các đỉnh ở khoảng cách $d[v]$, và $q_1$ cho các đỉnh ở khoảng cách $d[v] + 1$.
Một cạnh trọng số $0$ được thêm vào $q_0$, một cạnh trọng số $1$ vào $q_1$.
Khi $q_0$ cạn, mọi đỉnh ở khoảng cách hiện tại đã được xử lý, nên ta hoán đổi hai vector và khoảng cách hiện tại tăng thêm một.

```cpp
vector<int> d(n, INF);
d[s] = 0;
vector<int> q0, q1;
q0.push_back(s);
while (!q0.empty()) {
    int v = q0.back();
    q0.pop_back();
    for (auto edge : adj[v]) {
        int u = edge.first;
        int w = edge.second;
        if (d[v] + w < d[u]) {
            d[u] = d[v] + w;
            if (w == 0)
                q0.push_back(u);
            else
                q1.push_back(u);
        }
    }
    if (q0.empty())
        swap(q0, q1);
}
```

Viết theo cách này thì hai mức hiện rõ ràng: một đỉnh được thêm vào $q_0$ khi nó được tới ở khoảng cách hiện tại và vào $q_1$ khi nó được tới xa hơn một bước, nên cấu trúc của $Q$ minh họa ở trên được xây sẵn trong mã thay vì phải duy trì thủ công.
Một đỉnh được thêm vào $q_1$ rồi sau đó được cải thiện về khoảng cách hiện tại sẽ để lại bản sao cũ phía sau, nhưng bản sao cũ đó vô hại: khi cuối cùng nó được lấy ra, phép thử `d[v] + w < d[u]` không tìm thấy gì để cải thiện nữa.
Lưu ý rằng $q_0$ được dùng như ngăn xếp chứ không phải hàng đợi, điều này vô hại: tất cả các đỉnh của nó có cùng khoảng cách, nên thứ tự xử lý chúng không quan trọng.

Cùng thuật toán này thường được viết phổ biến hơn với một `deque` duy nhất, đẩy vào đầu cho trọng số $0$ và vào cuối cho trọng số $1$, sao cho `push_front` và `push_back` đóng vai trò của $q_0$ và $q_1$.
Hai vector được ưu tiên trong thực tế vì chúng tránh bộ nhớ chia khối của deque: trên các đồ thị đủ nhỏ để nằm trong cache, cách này đo được nhanh hơn khoảng $1.15$ lần, giảm xuống khoảng $1.06$ lần trên các đồ thị hàng triệu đỉnh, nơi độ trễ bộ nhớ chiếm ưu thế và lựa chọn container ít quan trọng hơn nhiều (xem [benchmark](https://github.com/ahhz/zero-one-bfs-queue) này).

Nếu không có cạnh nào trọng số $0$, thuật toán thoái hóa thành BFS thông thường, và trong trường hợp đó một [BFS](breadth-first-search.md) đơn giản vừa gọn hơn vừa nhanh hơn một chút.

## Thuật toán Dial { #dials-algorithm }

Ta có thể mở rộng điều này hơn nữa nếu cho phép trọng số các cạnh lớn hơn.
Nếu mọi cạnh trong đồ thị có trọng số $\le k$, thì các khoảng cách của các đỉnh trong hàng đợi sẽ chênh nhau tối đa $k$ so với khoảng cách từ $v$ tới nguồn.
Vậy ta có thể giữ $k + 1$ bucket cho các đỉnh trong hàng đợi, và bất cứ khi nào bucket tương ứng với khoảng cách nhỏ nhất trở nên rỗng, ta thực hiện dịch chuyển vòng để lấy bucket có khoảng cách cao hơn tiếp theo.
Sự mở rộng này được gọi là **thuật toán Dial**.

## Bài tập { #practice-problems }

- [Labyrinth](https://codeforces.com/contest/1063/problem/B)
- [KATHTHI](http://www.spoj.com/problems/KATHTHI/)
- [DoNotTurn](https://community.topcoder.com/stat?c=problem_statement&pm=10337)
- [Ocean Currents](https://onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=2620)
- [Olya and Energy Drinks](https://codeforces.com/problemset/problem/877/D)
- [Three States](https://codeforces.com/problemset/problem/590/C)
- [Colliding Traffic](https://onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2621)
- [CHamber of Secrets](https://codeforces.com/problemset/problem/173/B)
- [Spiral Maximum](https://codeforces.com/problemset/problem/173/C)
- [Minimum Cost to Make at Least One Valid Path in a Grid](https://leetcode.com/problems/minimum-cost-to-make-at-least-one-valid-path-in-a-grid)
