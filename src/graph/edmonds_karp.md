---
tags:
  - Translated
e_maxx_link: edmonds_karp
---

# Luồng cực đại - Ford-Fulkerson và Edmonds-Karp { #maximum-flow-ford-fulkerson-and-edmonds-karp }

Thuật toán Edmonds-Karp là một cách cài đặt phương pháp Ford-Fulkerson để tính luồng cực đại trong một mạng luồng.

## Mạng luồng { #flow-network }

Trước tiên hãy định nghĩa **mạng luồng**, **luồng** và **luồng cực đại** là gì.

Một **mạng** là một đồ thị có hướng $G$ với các đỉnh $V$ và các cạnh $E$, kết hợp với một hàm $c$, gán cho mỗi cạnh $e \in E$ một giá trị nguyên không âm, đó là **dung lượng** của $e$.
Một mạng như vậy được gọi là **mạng luồng**, nếu ta đánh dấu thêm hai đỉnh, một là **nguồn** và một là **đích**.

Một **luồng** trong mạng luồng là một hàm $f$, cũng gán cho mỗi cạnh $e$ một giá trị nguyên không âm, cụ thể là luồng trên cạnh đó.
Hàm này phải thỏa mãn hai điều kiện sau:

Luồng của một cạnh không được vượt quá dung lượng.

$$f(e) \le c(e)$$

Và tổng luồng đi vào một đỉnh $u$ phải bằng tổng luồng đi ra khỏi $u$, trừ tại các đỉnh nguồn và đích.

$$\sum_{(v, u) \in E} f((v, u)) = \sum_{(u, v) \in E} f((u, v))$$

Đỉnh nguồn $s$ chỉ có luồng đi ra, và đỉnh đích $t$ chỉ có luồng đi vào.

Dễ thấy rằng đẳng thức sau đúng:

$$\sum_{(s, u) \in E} f((s, u)) = \sum_{(u, t) \in E} f((u, t))$$

Một phép ẩn dụ hay cho mạng luồng là hình dung sau:
Ta biểu diễn các cạnh như các ống nước, dung lượng của một cạnh là lượng nước tối đa có thể chảy qua ống mỗi giây, và luồng của một cạnh là lượng nước hiện đang chảy qua ống mỗi giây.
Điều này giải thích cho điều kiện luồng thứ nhất. Không thể có nhiều nước chảy qua một ống hơn dung lượng của nó.
Các đỉnh đóng vai trò như các điểm nối, nơi nước chảy ra từ một số ống, rồi các đỉnh này phân phối nước theo cách nào đó sang các ống khác.
Điều này cũng giải thích cho điều kiện luồng thứ hai.
Tất cả nước đi vào phải được phân phối cho các ống khác ở mỗi điểm nối.
Nó không thể tự nhiên biến mất hay xuất hiện.
Nguồn $s$ là gốc của toàn bộ nước, và nước chỉ có thể thoát ra ở đích $t$.

Hình sau minh họa một mạng luồng.
Giá trị thứ nhất của mỗi cạnh biểu diễn luồng, ban đầu bằng 0, và giá trị thứ hai biểu diễn dung lượng.
<div style="text-align: center;">
  <img src="Flow1.png" alt="Mạng luồng">
</div>

Giá trị của luồng của một mạng là tổng tất cả các luồng được tạo ra ở nguồn $s$, hoặc tương đương là tổng tất cả các luồng được tiêu thụ ở đích $t$.
Một **luồng cực đại** là luồng có giá trị lớn nhất có thể.
Tìm luồng cực đại này của một mạng luồng chính là bài toán mà ta muốn giải.

Trong hình dung với ống nước, bài toán có thể được phát biểu như sau:
Ta có thể đẩy bao nhiêu nước qua các ống từ nguồn đến đích?

Hình sau cho thấy luồng cực đại trong mạng luồng.
<div style="text-align: center;">
  <img src="Flow9.png" alt="Luồng cực đại">
</div>

## Phương pháp Ford-Fulkerson { #ford-fulkerson-method }

Hãy định nghĩa thêm một khái niệm.
**Dung lượng dư** của một cạnh có hướng là dung lượng trừ đi luồng.
Cần lưu ý rằng nếu có luồng dọc theo một cạnh có hướng $(u, v)$ nào đó, thì cạnh ngược có dung lượng 0 và ta có thể định nghĩa luồng của nó là $f((v, u)) = -f((u, v))$.
Điều này cũng định nghĩa dung lượng dư cho tất cả các cạnh ngược.
Ta có thể tạo một **mạng dư** từ tất cả các cạnh này, đó chỉ là một mạng có cùng các đỉnh và cạnh, nhưng ta dùng các dung lượng dư làm dung lượng.

Phương pháp Ford-Fulkerson hoạt động như sau.
Đầu tiên, ta đặt luồng của mỗi cạnh bằng không.
Sau đó ta tìm một **đường đi tăng cường** (augmenting path) từ $s$ đến $t$.
Đường đi tăng luồng là một đường đi đơn giản trong đồ thị dư mà dung lượng dư dương trên tất cả các cạnh dọc đường đi đó.
Nếu tìm được đường đi như vậy, ta có thể tăng luồng dọc theo các cạnh này.
Ta tiếp tục tìm các đường đi tăng cường và tăng luồng.
Khi không còn đường đi tăng cường nào nữa, luồng đó là cực đại.

Hãy cụ thể hóa hơn, việc tăng luồng dọc theo một đường đi tăng cường nghĩa là gì.
Gọi $C$ là dung lượng dư nhỏ nhất của các cạnh trên đường đi.
Sau đó ta tăng luồng theo cách sau:
ta cập nhật $f((u, v)) ~\text{+=}~ C$ và $f((v, u)) ~\text{-=}~ C$ cho mỗi cạnh $(u, v)$ trên đường đi.

Dưới đây là một ví dụ minh họa phương pháp.
Ta dùng cùng mạng luồng như trên.
Ban đầu ta bắt đầu với luồng bằng 0.
<div style="text-align: center;">
  <img src="Flow1.png" alt="Mạng luồng">
</div>

Ta có thể tìm được đường đi $s - A - B - t$ với các dung lượng dư là 7, 5 và 8.
Giá trị nhỏ nhất của chúng là 5, do đó ta có thể tăng luồng dọc đường đi này thêm 5.
Điều này cho luồng bằng 5 cho mạng.
<div style="text-align: center;">
  <img src="Flow2.png" alt="Đường đi thứ nhất">
  <img src="Flow3.png" alt="Mạng sau đường đi thứ nhất">
</div>

Lại ta tìm một đường đi tăng cường, lần này ta tìm được $s - D - A - C - t$ với các dung lượng dư 4, 3, 3 và 5.
Do đó ta có thể tăng luồng thêm 3 và ta được luồng bằng 8 cho mạng.
<div style="text-align: center;">
  <img src="Flow4.png" alt="Đường đi thứ hai">
  <img src="Flow5.png" alt="Mạng sau đường đi thứ hai">
</div>

Lần này ta tìm được đường đi $s - D - C - B - t$ với các dung lượng dư 1, 2, 3 và 3, và do đó ta tăng luồng thêm 1.
<div style="text-align: center;">
  <img src="Flow6.png" alt="Đường đi thứ ba">
  <img src="Flow7.png" alt="Mạng sau đường đi thứ ba">
</div>

Lần này ta tìm được đường đi tăng cường $s - A - D - C - t$ với các dung lượng dư 2, 3, 1 và 2.
Ta có thể tăng luồng thêm 1.
Nhưng đường đi này rất thú vị.
Nó bao gồm cạnh ngược $(A, D)$.
Trong mạng luồng ban đầu, ta không được phép gửi bất kỳ luồng nào từ $A$ đến $D$.
Nhưng vì ta đã có luồng bằng 3 từ $D$ đến $A$, điều này là khả thi.
Trực giác của nó như sau:
Thay vì gửi luồng bằng 3 từ $D$ đến $A$, ta chỉ gửi 2 và bù lại bằng cách gửi thêm luồng bằng 1 từ $s$ đến $A$, cho phép ta gửi thêm luồng bằng 1 dọc đường đi $D - C - t$.
<div style="text-align: center;">
  <img src="Flow8.png" alt="Đường đi thứ tư">
  <img src="Flow9.png" alt="Mạng sau đường đi thứ tư">
</div>

Bây giờ, không thể tìm được đường đi tăng cường nào giữa $s$ và $t$, do đó luồng bằng $10$ này là lớn nhất có thể.
Ta đã tìm được luồng cực đại.

Cần lưu ý rằng phương pháp Ford-Fulkerson không chỉ định phương pháp tìm đường đi tăng cường.
Các cách tiếp cận khả thi là dùng [DFS](depth-first-search.md) hoặc [BFS](breadth-first-search.md), cả hai đều chạy trong $O(E)$.
Nếu tất cả dung lượng của mạng là số nguyên, thì với mỗi đường đi tăng cường, luồng của mạng tăng ít nhất 1 (để biết thêm chi tiết xem [Định lý luồng nguyên](#integral-theorem)).
Do đó, độ phức tạp của Ford-Fulkerson là $O(E F)$, với $F$ là luồng cực đại của mạng.
Trong trường hợp dung lượng hữu tỉ, thuật toán cũng sẽ kết thúc, nhưng độ phức tạp không bị chặn trên.
Trong trường hợp dung lượng vô tỉ, thuật toán có thể không bao giờ kết thúc, và thậm chí có thể không hội tụ về luồng cực đại.

## Thuật toán Edmonds-Karp { #edmonds-karp-algorithm }

Thuật toán Edmonds-Karp chỉ là một cách cài đặt phương pháp Ford-Fulkerson dùng [BFS](breadth-first-search.md) để tìm các đường đi tăng cường.
Thuật toán này được Yefim Dinitz công bố lần đầu năm 1970, và sau đó được Jack Edmonds và Richard Karp độc lập công bố năm 1972.

Độ phức tạp có thể được đưa ra độc lập với luồng cực đại.
Thuật toán chạy trong thời gian $O(V E^2)$, ngay cả với dung lượng vô tỉ.
Trực giác là, mỗi lần ta tìm được một đường đi tăng cường thì một trong các cạnh trở nên bão hòa, và khoảng cách từ cạnh đó đến $s$ sẽ dài hơn nếu nó xuất hiện lại sau đó trong một đường đi tăng cường khác.
Độ dài của các đường đi đơn giản bị chặn trên bởi $V$.

### Cài đặt { #implementation }

Ma trận `capacity` lưu dung lượng cho mọi cặp đỉnh.
`adj` là danh sách kề của **đồ thị vô hướng**, vì ta cũng phải dùng các cạnh ngược của cạnh có hướng khi tìm đường đi tăng cường.

Hàm `maxflow` sẽ trả về giá trị của luồng cực đại.
Trong quá trình thuật toán, ma trận `capacity` thực tế sẽ lưu dung lượng dư của mạng.
Giá trị luồng trên mỗi cạnh thực tế sẽ không được lưu, nhưng dễ dàng mở rộng cài đặt — bằng cách dùng thêm một ma trận — để cũng lưu luồng và trả về nó.

```{.cpp file=edmondskarp}
int n;
vector<vector<int>> capacity;
vector<vector<int>> adj;

int bfs(int s, int t, vector<int>& parent) {
    fill(parent.begin(), parent.end(), -1);
    parent[s] = -2;
    queue<pair<int, int>> q;
    q.push({s, INF});

    while (!q.empty()) {
        int cur = q.front().first;
        int flow = q.front().second;
        q.pop();

        for (int next : adj[cur]) {
            if (parent[next] == -1 && capacity[cur][next]) {
                parent[next] = cur;
                int new_flow = min(flow, capacity[cur][next]);
                if (next == t)
                    return new_flow;
                q.push({next, new_flow});
            }
        }
    }

    return 0;
}

int maxflow(int s, int t) {
    int flow = 0;
    vector<int> parent(n);
    int new_flow;

    while (new_flow = bfs(s, t, parent)) {
        flow += new_flow;
        int cur = t;
        while (cur != s) {
            int prev = parent[cur];
            capacity[prev][cur] -= new_flow;
            capacity[cur][prev] += new_flow;
            cur = prev;
        }
    }

    return flow;
}
```

## Định lý luồng nguyên ## { #integral-theorem }

Định lý nói rằng, nếu mọi dung lượng trong mạng là số nguyên, thì kích thước của luồng cực đại là số nguyên, và tồn tại một luồng cực đại sao cho luồng trên mỗi cạnh cũng là số nguyên. Đặc biệt, phương pháp Ford-Fulkerson tìm được luồng như vậy.

## Định lý max-flow min-cut { #max-flow-min-cut-theorem }

Một **lát cắt $s$-$t$** là một cách chia các đỉnh của mạng luồng thành hai tập, sao cho một tập chứa nguồn $s$ và tập kia chứa đích $t$.
Dung lượng của một lát cắt $s$-$t$ được định nghĩa là tổng các dung lượng của các cạnh đi từ phía nguồn sang phía đích.

Hiển nhiên, ta không thể gửi nhiều luồng hơn từ $s$ đến $t$ hơn dung lượng của bất kỳ lát cắt $s$-$t$ nào.
Do đó, luồng cực đại bị chặn trên bởi dung lượng của lát cắt nhỏ nhất.

Định lý max-flow min-cut còn đi xa hơn.
Nó nói rằng dung lượng của luồng cực đại phải bằng dung lượng của lát cắt nhỏ nhất.

Trong hình sau, bạn có thể thấy lát cắt nhỏ nhất của mạng luồng ta đã dùng trước đó.
Nó cho thấy dung lượng của lát cắt $\{s, A, D\}$ và $\{B, C, t\}$ là $5 + 3 + 2 = 10$, bằng với luồng cực đại mà ta đã tìm được.
Các lát cắt khác sẽ có dung lượng lớn hơn, chẳng hạn dung lượng giữa $\{s, A\}$ và $\{B, C, D, t\}$ là $4 + 3 + 5 = 12$.
<div style="text-align: center;">
  <img src="Cut.png" alt="Cut nhỏ nhất">
</div>

Một lát cắt nhỏ nhất có thể được tìm sau khi thực hiện tính luồng cực đại bằng phương pháp Ford-Fulkerson.
Một lát cắt nhỏ nhất khả dĩ như sau:
tập tất cả các đỉnh có thể đến được từ $s$ trong đồ thị dư (dùng các cạnh có dung lượng dư dương), và tập tất cả các đỉnh còn lại.
Phép chia này có thể dễ dàng tìm được bằng [DFS](depth-first-search.md) bắt đầu từ $s$.

## Bài tập { #practice-problems }
- [Codeforces - Array and Operations](https://codeforces.com/contest/498/problem/c)
- [Codeforces - Red-Blue Graph](https://codeforces.com/contest/1288/problem/f)
- [CSES - Download Speed](https://cses.fi/problemset/task/1694)
- [CSES - Police Chase](https://cses.fi/problemset/task/1695)
- [CSES - School Dance](https://cses.fi/problemset/task/1696)
- [CSES - Distinct Routes](https://cses.fi/problemset/task/1711)
