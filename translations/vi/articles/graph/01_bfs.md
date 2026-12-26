---
tags:
  - Original
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/01_bfs.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# 0-1 BFS {#0-1-bfs}

Điều nổi tiếng là bạn có thể tìm thấy các đường đi ngắn nhất giữa một nguồn duy nhất và tất cả các đỉnh khác trong $O(|E|)$ bằng cách sử dụng [tìm kiếm theo chiều rộng](breadth-first-search.md) trong **đồ thị không trọng số**, tức là khoảng cách là số cạnh tối thiểu mà bạn cần đi qua từ nguồn đến một đỉnh khác.
Chúng ta có thể hiểu đồ thị như vậy cũng là đồ thị có trọng số, trong đó mọi cạnh đều có trọng số $1$.
Nếu không phải tất cả các cạnh trong đồ thị đều có cùng trọng số thì chúng ta cần một thuật toán tổng quát hơn, như [Dijkstra](dijkstra.md) chạy trong thời gian $O(|V|^2 + |E|)$ hoặc $O(|E| \log |V|)$.

Tuy nhiên, nếu trọng số bị hạn chế hơn, chúng tôi thường có thể làm tốt hơn.
Trong bài viết này, chúng tôi trình bày cách có thể sử dụng BFS để giải quyết vấn đề SSSP (đường dẫn ngắn nhất một nguồn) trong $O(|E|)$, nếu trọng số của mỗi cạnh là $0$ hoặc $1$.

## Thuật toán {#algorithm}

Chúng tôi có thể phát triển thuật toán bằng cách nghiên cứu kỹ thuật toán Dijkstra và suy nghĩ về những hậu quả mà đồ thị đặc biệt của chúng tôi mang lại.
Dạng chung của thuật toán Dijkstra là (ở đây `set` được sử dụng cho hàng đợi ưu tiên):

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

Chúng ta có thể nhận thấy rằng sự khác biệt giữa khoảng cách giữa nguồn `s` và hai đỉnh khác trong hàng đợi khác nhau nhiều nhất là một.
Đặc biệt, chúng tôi biết rằng $d[v] \le d[u] \le d[v] + 1$ cho mỗi $u \in Q$.
Lý do cho điều này là vì chúng ta chỉ thêm các đỉnh có khoảng cách bằng nhau hoặc có khoảng cách cộng 1 vào hàng đợi trong mỗi lần lặp.
Giả sử tồn tại một $u$ trong hàng đợi có $d[u] - d[v] > 1$, thì $u$ phải được chèn vào hàng đợi thông qua một đỉnh khác $t$ có $d[t] \ge d[u] - 1 > d[v]$.
Tuy nhiên điều này là không thể, vì thuật toán Dijkstra lặp qua các đỉnh theo thứ tự tăng dần.

Điều này có nghĩa là thứ tự của hàng đợi trông như thế này:

$$Q = \underbrace{v}_{d[v]}, \dots, \underbrace{u}_{d[v]}, \underbrace{m}_{d[v]+1} \dots \underbrace{n}_{d[v]+1}$$

Cấu trúc này đơn giản đến mức chúng ta không cần hàng đợi ưu tiên thực sự, tức là sử dụng cây nhị phân cân bằng sẽ là quá mức cần thiết.
Vì hàng đợi chỉ giữ hai khoảng cách riêng biệt nên chúng ta có thể giữ chúng trong hai vectơ riêng biệt: $q_0$ cho các đỉnh ở khoảng cách $d[v]$ và $q_1$ cho các đỉnh ở khoảng cách $d[v] + 1$.
Một cạnh của trọng số $0$ gắn vào $q_0$, một cạnh của trọng số $1$ gắn vào $q_1$.
Khi hết $q_0$, mọi đỉnh ở khoảng cách hiện tại đã được xử lý, vì vậy chúng tôi hoán đổi hai vectơ và khoảng cách hiện tại tăng thêm một.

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

Viết theo cách này, hai cấp độ rõ ràng: một đỉnh được thêm vào $q_0$ khi nó đạt đến khoảng cách hiện tại và vào $q_1$ khi nó đạt được một bước xa hơn, do đó cấu trúc của $Q$ hiển thị ở trên được tích hợp vào mã thay vì được duy trì bằng tay.
Một đỉnh đã được thêm vào $q_1$ và sau đó được cải thiện đến khoảng cách hiện tại sẽ để lại bản sao cũ của nó, nhưng bản sao cũ thì vô hại: khi cuối cùng nó được bật lên, `d[v] + w < d[u]` thử nghiệm không tìm thấy gì còn lại để cải thiện.
Lưu ý rằng $q_0$ được sử dụng như một ngăn xếp chứ không phải một hàng đợi, điều này vô hại: tất cả các đỉnh của nó đều có cùng khoảng cách, do đó thứ tự chúng được xử lý không quan trọng.

Thuật toán tương tự thường được viết với một `deque` duy nhất, đẩy lên phía trước cho trọng số $0$ và đẩy ra phía sau cho trọng số $1$, để `push_front` và `push_back` đóng vai trò của $q_0$ và $q_1$.
Trong thực tế, hai vectơ được ưu tiên hơn vì chúng tránh được bộ lưu trữ phân đoạn của deque: trên các đồ thị đủ nhỏ để lưu trong bộ đệm, biện pháp này nhanh hơn khoảng $1.15$ lần, giảm xuống khoảng $1.06$ lần trên các đồ thị với hàng triệu đỉnh, trong đó độ trễ bộ nhớ chiếm ưu thế và việc lựa chọn vùng chứa ít quan trọng hơn nhiều (xem [điểm chuẩn](https://github.com/ahhz/zero-one-bfs-queue) này).

Nếu không có cạnh nào có trọng số $0$, thì thuật toán sẽ suy biến thành BFS thông thường và trong trường hợp đó, [BFS](breadth-first-search.md) đơn giản vừa đơn giản hơn vừa nhanh hơn một chút.

## Thuật toán quay số {#dials-algorithm}

Chúng tôi có thể mở rộng điều này hơn nữa nếu chúng tôi cho phép trọng số của các cạnh lớn hơn nữa.
Nếu mọi cạnh trong đồ thị có trọng số $\le k$ thì khoảng cách của các đỉnh trong hàng đợi sẽ khác nhau nhiều nhất là $k$ so với khoảng cách của $v$ đến nguồn.
Vì vậy, chúng tôi có thể giữ các nhóm $k + 1$ cho các đỉnh trong hàng đợi và bất cứ khi nào nhóm tương ứng với khoảng cách nhỏ nhất trống, chúng tôi sẽ thực hiện dịch chuyển theo chu kỳ để có được nhóm có khoảng cách cao hơn tiếp theo.
Tiện ích mở rộng này được gọi là thuật toán ** của **Dial.

## Vấn đề thực hành {#practice-problems}

- [Mê cung](https://codeforces.com/contest/1063/problem/B)
- [KATHTHI](http://www.spoj.com/problems/KATHTHI/)
- [Không Xoay](https://community.topcoder.com/stat?c=problem_statement&pm=10337)
- [Dòng hải lưu](https://onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=2620)
- [Olya và Nước tăng lực](https://codeforces.com/problemset/problem/877/D)
- [Ba bang](https://codeforces.com/problemset/problem/590/C)
- [Giao thông va chạm](https://onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2621)
- [Phòng chứa bí mật](https://codeforces.com/problemset/problem/173/B)
- [Tối đa xoắn ốc](https://codeforces.com/problemset/problem/173/C)
- [Chi phí tối thiểu để tạo ít nhất một đường dẫn hợp lệ trong lưới](https://leetcode.com/problems/minimum-cost-to-make-at-least-one-valid-path-in-a-grid)
