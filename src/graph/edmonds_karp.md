---
tags:
  - Translated
e_maxx_link: edmonds_karp
---

# Luồng cực đại - Ford-Fulkerson và Edmonds-Karp { #maximum-flow-ford-fulkerson-and-edmonds-karp }

Thuật toán Edmonds-Karp là một cách cài đặt phương pháp Ford-Fulkerson để tính luồng cực đại trong một mạng luồng.

## Mạng luồng { #flow-network }

Trước tiên, hãy định nghĩa **mạng luồng**, **luồng** và **luồng cực đại** là gì.

Một **mạng** là một đồ thị có hướng $G$ với các đỉnh $V$ và các cạnh $E$, đi kèm một hàm $c$ gán cho mỗi cạnh $e \in E$ một giá trị nguyên không âm, gọi là **sức chứa** của $e$.
Mạng như vậy được gọi là **mạng luồng** nếu ta đánh dấu thêm hai đỉnh, một làm **nguồn** và một làm **đích**.

**Luồng** trong một mạng luồng là một hàm $f$ cũng gán cho mỗi cạnh $e$ một giá trị nguyên không âm, gọi là luồng.
Hàm này phải thỏa mãn hai điều kiện sau:

Luồng của một cạnh không được vượt quá sức chứa.

$$f(e) \le c(e)$$

Và tổng luồng đi vào một đỉnh $u$ phải bằng tổng luồng đi ra khỏi $u$, trừ ở đỉnh nguồn và đỉnh đích.

$$\sum_{(v, u) \in E} f((v, u)) = \sum_{(u, v) \in E} f((u, v))$$

Đỉnh nguồn $s$ chỉ có luồng đi ra, và đỉnh đích $t$ chỉ có luồng đi vào.

Dễ thấy rằng phương trình sau đúng:

$$\sum_{(s, u) \in E} f((s, u)) = \sum_{(u, t) \in E} f((u, t))$$

Một phép ẩn dụ hay cho mạng luồng là hình dung sau:
Ta biểu diễn các cạnh như các ống nước, sức chứa của một cạnh là lượng nước tối đa có thể chảy qua ống mỗi giây, và luồng của một cạnh là lượng nước hiện tại đang chảy qua ống mỗi giây.
Điều này gợi ý điều kiện luồng thứ nhất: không thể có nhiều nước chảy qua ống hơn sức chứa của nó.
Các đỉnh đóng vai trò như các mối nối, nơi nước chảy ra từ một số ống, rồi các đỉnh này phân phối nước theo một cách nào đó đến các ống khác.
Điều này cũng gợi ý điều kiện luồng thứ hai.
Toàn bộ nước chảy vào phải được phân phối cho các ống khác tại mỗi mối nối.
Nó không thể tự nhiên biến mất hay xuất hiện.
Nguồn $s$ là gốc của mọi dòng nước, và nước chỉ có thể thoát ra ở đích $t$.

Hình sau cho thấy một mạng luồng.
Giá trị thứ nhất của mỗi cạnh biểu thị luồng, ban đầu là 0, và giá trị thứ hai biểu thị sức chứa.
<div style="text-align: center;">
  <img src="Flow1.png" alt="Mạng luồng">
</div>

Giá trị luồng của một mạng là tổng của tất cả luồng được sản xuất tại nguồn $s$, hoặc tương đương là tổng của tất cả luồng được tiêu thụ tại đích $t$.
**Luồng cực đại** là một luồng có giá trị lớn nhất có thể.
Tìm luồng cực đại này của một mạng luồng chính là bài toán ta muốn giải.

Trong phép ẩn dụ ống nước, bài toán có thể phát biểu như sau:
bao nhiêu nước ta có thể đẩy qua các ống từ nguồn đến đích?

Hình sau cho thấy luồng cực đại trong mạng luồng.
<div style="text-align: center;">
  <img src="Flow9.png" alt="Luồng cực đại">
</div>

## Phương pháp Ford-Fulkerson { #ford-fulkerson-method }

Hãy định nghĩa thêm một thứ nữa.
**Sức chứa dư** của một cạnh có hướng là sức chứa trừ đi luồng.
Cần lưu ý rằng nếu có luồng dọc theo một cạnh có hướng nào đó $(u, v)$, thì cạnh ngược có sức chứa 0 và ta có thể định nghĩa luồng của nó là $f((v, u)) = -f((u, v))$.
Điều này cũng định nghĩa sức chứa dư cho tất cả các cạnh ngược.
Ta có thể tạo một **mạng dư** từ tất cả các cạnh này, vốn chỉ là một mạng có cùng các đỉnh và cạnh, nhưng ta dùng sức chứa dư làm sức chứa.

Phương pháp Ford-Fulkerson hoạt động như sau.
Trước tiên, ta đặt luồng của mỗi cạnh bằng không.
Sau đó ta tìm một **đường tăng luồng** (augmenting path) từ $s$ đến $t$.
Đường tăng luồng là một đường đơn trong đồ thị dư mà sức chứa dư dương với mọi cạnh trên đường đó.
Nếu tìm thấy đường như vậy, ta có thể tăng luồng dọc các cạnh này.
Ta tiếp tục tìm đường tăng luồng và tăng luồng.
Một khi không còn đường tăng luồng nào, luồng là cực đại.

Hãy nói cụ thể hơn việc tăng luồng dọc một đường tăng luồng nghĩa là gì.
Gọi $C$ là sức chứa dư nhỏ nhất của các cạnh trên đường.
Sau đó ta tăng luồng theo cách sau:
tại mỗi cạnh $(u, v)$ trên đường, ta cập nhật $f((u, v)) ~\text{+=}~ C$ và $f((v, u)) ~\text{-=}~ C$.

Đây là một ví dụ minh họa phương pháp.
Ta dùng cùng mạng luồng như trên.
Ban đầu ta bắt đầu với luồng 0.
<div style="text-align: center;">
  <img src="Flow1.png" alt="Mạng luồng">
</div>

Ta có thể tìm đường $s - A - B - t$ với sức chứa dư lần lượt là 7, 5 và 8.
Giá trị nhỏ nhất là 5, do đó ta có thể tăng luồng dọc đường này thêm 5.
Điều này cho luồng 5 của mạng.
<div style="text-align: center;">
  <img src="Flow2.png" alt="Đường thứ nhất">
  <img src="Flow3.png" alt="Mạng sau đường thứ nhất">
</div>

Lại tìm một đường tăng luồng, lần này ta tìm được $s - D - A - C - t$ với sức chứa dư lần lượt là 4, 3, 3 và 5.
Do đó ta có thể tăng luồng thêm 3 và ta được luồng 8 cho mạng.
<div style="text-align: center;">
  <img src="Flow4.png" alt="Đường thứ hai">
  <img src="Flow5.png" alt="Mạng sau đường thứ hai">
</div>

Lần này ta tìm đường $s - D - C - B - t$ với sức chứa dư lần lượt là 1, 2, 3 và 3, và do đó ta tăng luồng thêm 1.
<div style="text-align: center;">
  <img src="Flow6.png" alt="Đường thứ ba">
  <img src="Flow7.png" alt="Mạng sau đường thứ ba">
</div>

Lần này ta tìm được đường tăng luồng $s - A - D - C - t$ với sức chứa dư lần lượt là 2, 3, 1 và 2.
Ta có thể tăng luồng thêm 1.
Nhưng đường này rất thú vị.
Nó bao gồm cạnh ngược $(A, D)$.
Trong mạng luồng ban đầu, ta không được phép gửi luồng nào từ $A$ đến $D$.
Nhưng vì ta đã có luồng 3 từ $D$ đến $A$, điều này là khả thi.
Trực giác là như sau:
Thay vì gửi luồng 3 từ $D$ đến $A$, ta chỉ gửi 2 và bù đắp điều này bằng cách gửi thêm luồng 1 từ $s$ đến $A$, cho phép ta gửi thêm luồng 1 dọc đường $D - C - t$.
<div style="text-align: center;">
  <img src="Flow8.png" alt="Đường thứ tư">
  <img src="Flow9.png" alt="Mạng sau đường thứ tư">
</div>

Bây giờ, không thể tìm đường tăng luồng giữa $s$ và $t$, do đó luồng $10$ này là lớn nhất có thể.
Ta đã tìm được luồng cực đại.

Cần lưu ý rằng phương pháp Ford-Fulkerson không quy định cách tìm đường tăng luồng.
Các cách tiếp cận khả thi là dùng [DFS](depth-first-search.md) hoặc [BFS](breadth-first-search.md), cả hai đều chạy trong $O(E)$.
Nếu tất cả sức chứa của mạng là số nguyên, thì với mỗi đường tăng luồng luồng của mạng tăng ít nhất 1 (xem thêm [Định lý luồng nguyên](#integral-theorem) để biết chi tiết).
Do đó, độ phức tạp của Ford-Fulkerson là $O(E F)$, trong đó $F$ là luồng cực đại của mạng.
Trong trường hợp sức chứa hữu tỉ, thuật toán vẫn dừng, nhưng độ phức tạp không bị chặn.
Trong trường hợp sức chứa vô tỉ, thuật toán có thể không bao giờ dừng, và thậm chí có thể không hội tụ về luồng cực đại.

## Thuật toán Edmonds-Karp { #edmonds-karp-algorithm }

Thuật toán Edmonds-Karp chỉ là một cách cài đặt phương pháp Ford-Fulkerson sử dụng [BFS](breadth-first-search.md) để tìm đường tăng luồng.
Thuật toán này được công bố lần đầu bởi Yefim Dinitz vào năm 1970, và sau đó độc lập được công bố bởi Jack Edmonds và Richard Karp vào năm 1972.

Độ phức tạp có thể phát biểu độc lập với luồng cực đại.
Thuật toán chạy trong thời gian $O(V E^2)$, kể cả với sức chứa vô tỉ.
Trực giác là, mỗi lần ta tìm được một đường tăng luồng thì một cạnh trở nên bão hòa, và khoảng cách từ cạnh đó đến $s$ sẽ dài hơn nếu nó xuất hiện lại sau đó trong một đường tăng luồng.
Độ dài các đường đơn bị chặn bởi $V$.

### Cài đặt { #implementation }

Ma trận `capacity` lưu sức chứa cho mọi cặp đỉnh.
`adj` là danh sách kề của **đồ thị vô hướng**, vì ta cũng phải dùng cạnh ngược của các cạnh có hướng khi tìm đường tăng luồng.

Hàm `maxflow` sẽ trả về giá trị luồng cực đại.
Trong quá trình thuật toán, ma trận `capacity` thực tế sẽ lưu sức chứa dư của mạng.
Giá trị luồng của mỗi cạnh thực tế không được lưu, nhưng có thể mở rộng cài đặt — bằng cách dùng một ma trận bổ sung — để cũng lưu luồng và trả về nó.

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

## Định lý luồng nguyên ## { #integral-theorem}

Định lý phát biểu rằng nếu mọi sức chứa trong mạng đều là số nguyên, thì kích thước của luồng cực đại là số nguyên, và có một luồng cực đại sao cho luồng trên mỗi cạnh cũng là số nguyên. Cụ thể, phương pháp Ford-Fulkerson tìm được luồng như vậy.

## Định lý max-flow min-cut { #max-flow-min-cut-theorem }

**Cắt $s$-$t$** là một phép phân hoạch các đỉnh của một mạng luồng thành hai tập, sao cho một tập chứa nguồn $s$ và tập còn lại chứa đích $t$.
Sức chứa của một cắt $s$-$t$ được định nghĩa là tổng sức chứa của các cạnh đi từ phía nguồn sang phía đích.

Rõ ràng, ta không thể gửi nhiều luồng từ $s$ đến $t$ hơn sức chứa của bất kỳ cắt $s$-$t$ nào.
Do đó, luồng cực đại bị chặn bởi sức chứa cắt nhỏ nhất.

Định lý max-flow min-cut còn đi xa hơn.
Nó phát biểu rằng sức chứa của luồng cực đại phải bằng sức chứa của cắt nhỏ nhất.

Trong hình sau, bạn có thể thấy cắt nhỏ nhất của mạng luồng ta đã dùng trước đó.
Nó cho thấy sức chứa của cắt $\{s, A, D\}$ và $\{B, C, t\}$ là $5 + 3 + 2 = 10$, bằng với luồng cực đại mà ta tìm được.
Các cắt khác sẽ có sức chứa lớn hơn, ví dụ sức chứa giữa $\{s, A\}$ và $\{B, C, D, t\}$ là $4 + 3 + 5 = 12$.
<div style="text-align: center;">
  <img src="Cut.png" alt="Cắt nhỏ nhất">
</div>

Một cắt nhỏ nhất có thể tìm được sau khi thực hiện tính luồng cực đại bằng phương pháp Ford-Fulkerson.
Một cắt nhỏ nhất khả thi là như sau:
tập tất cả các đỉnh có thể tới được từ $s$ trong đồ thị dư (sử dụng các cạnh có sức chứa dư dương), và tập tất cả các đỉnh còn lại.
Phép phân hoạch này có thể dễ dàng tìm được bằng [DFS](depth-first-search.md) bắt đầu từ $s$.

## Bài tập { #practice-problems }
- [Codeforces - Array and Operations](https://codeforces.com/contest/498/problem/c)
- [Codeforces - Red-Blue Graph](https://codeforces.com/contest/1288/problem/f)
- [CSES - Download Speed](https://cses.fi/problemset/task/1694)
- [CSES - Police Chase](https://cses.fi/problemset/task/1695)
- [CSES - School Dance](https://cses.fi/problemset/task/1696)
- [CSES - Distinct Routes](https://cses.fi/problemset/task/1711)
