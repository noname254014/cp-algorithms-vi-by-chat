---
tags:
  - Translated
e_maxx_link: min_cost_flow
---

# Luồng chi phí nhỏ nhất — Thuật toán đường đi ngắn nhất liên tiếp { #minimum-cost-flow-successive-shortest-path-algorithm }

Cho một mạng $G$ gồm $n$ đỉnh và $m$ cạnh.
Với mỗi cạnh (nói chung, các cạnh có hướng, nhưng xem bên dưới), sức chứa (một số nguyên không âm) và chi phí trên mỗi đơn vị luồng dọc theo cạnh này (một số nguyên nào đó) được cho.
Ngoài ra đỉnh nguồn $s$ và đỉnh đích $t$ được đánh dấu.

Với một giá trị $K$ cho trước, ta phải tìm một luồng có giá trị này, và trong tất cả các luồng có giá trị này ta phải chọn luồng có chi phí thấp nhất.
Bài toán này được gọi là **bài toán luồng chi phí nhỏ nhất**.

Đôi khi bài toán được cho hơi khác một chút:
bạn muốn tìm luồng cực đại, và trong tất cả các luồng cực đại bạn muốn tìm cái có chi phí nhỏ nhất.
Đây được gọi là **bài toán luồng cực đại chi phí nhỏ nhất**.

Cả hai bài toán này có thể được giải hiệu quả bằng thuật toán các đường đi ngắn nhất liên tiếp.

## Thuật toán { #algorithm }

Thuật toán này rất giống với [Edmonds-Karp](edmonds_karp.md) để tính luồng cực đại.

### Trường hợp đơn giản nhất { #simplest-case }

Trước tiên ta chỉ xét trường hợp đơn giản nhất, trong đó đồ thị có hướng, và có tối đa một cạnh giữa bất kỳ cặp đỉnh nào (ví dụ, nếu $(i, j)$ là một cạnh trong đồ thị, thì $(j, i)$ không thể cũng là một phần của nó).

Gọi $U_{i j}$ là sức chứa của một cạnh $(i, j)$ nếu cạnh này tồn tại.
Và gọi $C_{i j}$ là chi phí trên mỗi đơn vị luồng dọc theo cạnh $(i, j)$ này.
Và cuối cùng gọi $F_{i, j}$ là luồng dọc theo cạnh $(i, j)$.
Ban đầu tất cả các giá trị luồng bằng 0.

Ta **sửa đổi** mạng như sau:
với mỗi cạnh $(i, j)$ ta thêm **cạnh ngược** $(j, i)$ vào mạng với sức chứa $U_{j i} = 0$ và chi phí $C_{j i} = -C_{i j}$.
Vì, theo các ràng buộc của chúng ta, cạnh $(j, i)$ không nằm trong mạng trước đó, ta vẫn có một mạng không phải là đa đồ thị (đồ thị có cạnh song song).
Ngoài ra ta sẽ luôn giữ điều kiện $F_{j i} = -F_{i j}$ đúng trong các bước của thuật toán.

Ta định nghĩa **mạng dư** cho một luồng $F$ cố định nào đó như sau (giống như trong thuật toán Ford-Fulkerson):
mạng dư chỉ chứa các cạnh chưa bão hòa (tức là các cạnh mà $F_{i j} < U_{i j}$), và sức chứa dư của mỗi cạnh như vậy là $R_{i j} = U_{i j} - F_{i j}$.

Bây giờ ta có thể nói về **thuật toán** để tính luồng chi phí nhỏ nhất.
Ở mỗi vòng lặp của thuật toán, ta tìm đường đi ngắn nhất trong đồ thị dư từ $s$ đến $t$.
Khác với Edmonds-Karp, ta tìm đường đi ngắn nhất theo chi phí của đường đi thay vì số cạnh.
Nếu không còn đường đi như vậy nữa, thì thuật toán kết thúc. Nếu luồng hiện tại chưa đạt đến $K$, thì không có luồng có giá trị $K$ tồn tại; nếu không thì $F$ là luồng mong muốn.
Nếu một đường đi được tìm thấy, ta tăng luồng dọc theo nó nhiều nhất có thể (tức là ta tìm sức chứa dư tối thiểu $R$ của đường đi, và tăng luồng thêm đúng lượng đó, và giảm luồng trên các cạnh ngược cũng đúng bằng lượng đó).
Nếu ở một điểm nào đó luồng đạt đến giá trị $K$, thì ta dừng thuật toán (lưu ý rằng ở vòng lặp cuối cùng của thuật toán, cần tăng luồng chỉ thêm một lượng sao cho giá trị luồng cuối cùng không vượt quá $K$).

Không khó để thấy rằng nếu ta đặt $K$ là vô hạn, thì thuật toán sẽ tìm luồng cực đại chi phí nhỏ nhất.
Vậy cả hai biến thể của bài toán đều có thể được giải bằng cùng một thuật toán.

### Đồ thị vô hướng / đa đồ thị { #undirected-graphs-multigraphs }

Trường hợp đồ thị vô hướng hoặc đa đồ thị không khác về khái niệm so với thuật toán ở trên.
Thuật toán cũng sẽ hoạt động trên các đồ thị này.
Tuy nhiên việc cài đặt nó trở nên khó hơn một chút.

Một **cạnh vô hướng** $(i, j)$ thực chất giống hai cạnh có hướng $(i, j)$ và $(j, i)$ với cùng sức chứa và chi phí.
Vì thuật toán luồng chi phí nhỏ nhất mô tả ở trên tạo ra một cạnh ngược cho mỗi cạnh có hướng, nên nó tách cạnh vô hướng thành $4$ cạnh có hướng, và ta thực sự thu được một **đa đồ thị**.

Ta xử lý các **cạnh song song** như thế nào?
Trước tiên luồng của mỗi cạnh song song phải được giữ riêng biệt.
Thứ hai, khi tìm đường đi ngắn nhất, cần tính đến việc quan trọng là cạnh nào trong các cạnh song song được dùng trong đường đi.
Vậy thay vì chỉ dùng mảng đỉnh cha thông thường, ta phải lưu thêm chỉ số của cạnh đã đi qua cùng với đỉnh cha.
Thứ ba, khi luồng tăng dọc theo một cạnh nào đó, cần giảm luồng dọc theo cạnh ngược.
Vì có các cạnh song song, ta phải lưu, với mỗi cạnh, chỉ số của cạnh ngược tương ứng.

Không có trở ngại nào khác với các đồ thị vô hướng hoặc đa đồ thị.

### Độ phức tạp { #complexity }

Thuật toán ở đây nói chung là hàm mũ theo kích thước đầu vào. Cụ thể hơn, trong trường hợp xấu nhất nó có thể chỉ đẩy được $1$ đơn vị luồng ở mỗi vòng lặp, mất $O(F)$ vòng lặp để tìm một luồng chi phí nhỏ nhất có kích thước $F$, cho tổng thời gian chạy là $O(F \cdot T)$, trong đó $T$ là thời gian cần để tìm đường đi ngắn nhất từ nguồn đến đích.

Nếu thuật toán [Bellman-Ford](bellman_ford.md) được dùng cho việc này, thì thời gian chạy là $O(F mn)$. Cũng có thể sửa đổi [thuật toán Dijkstra](dijkstra.md), sao cho nó cần $O(nm)$ tiền xử lý như một bước ban đầu rồi hoạt động trong $O(m \log n)$ mỗi vòng lặp, cho tổng thời gian chạy là $O(mn + F m \log n)$. [Tại đây](http://web.archive.org/web/20211009144446/https://min-25.hatenablog.com/entry/2018/03/19/235802) là một bộ sinh đồ thị, mà trên đó thuật toán như vậy sẽ cần thời gian $O(2^{n/2} n^2 \log n)$.

Thuật toán Dijkstra đã sửa đổi dùng cái gọi là các thế năng (potential) từ [thuật toán Johnson](https://en.wikipedia.org/wiki/Johnson%27s_algorithm). Có thể kết hợp ý tưởng của thuật toán này và thuật toán Dinic để giảm số vòng lặp từ $F$ xuống $\min(F, nC)$, trong đó $C$ là chi phí lớn nhất tìm được trong các cạnh. Bạn có thể đọc thêm về các thế năng và sự kết hợp của chúng với thuật toán Dinic [tại đây](https://codeforces.com/blog/entry/105658).

## Cài đặt { #implementation }

Dưới đây là một cài đặt dùng [thuật toán SPFA](bellman_ford.md) cho trường hợp đơn giản nhất.

```{.cpp file=min_cost_flow_successive_shortest_path}
struct Edge
{
    int from, to, capacity, cost;
};

vector<vector<int>> adj, cost, capacity;

const int INF = 1e9;

void shortest_paths(int n, int v0, vector<int>& d, vector<int>& p) {
    d.assign(n, INF);
    d[v0] = 0;
    vector<bool> inq(n, false);
    queue<int> q;
    q.push(v0);
    p.assign(n, -1);

    while (!q.empty()) {
        int u = q.front();
        q.pop();
        inq[u] = false;
        for (int v : adj[u]) {
            if (capacity[u][v] > 0 && d[v] > d[u] + cost[u][v]) {
                d[v] = d[u] + cost[u][v];
                p[v] = u;
                if (!inq[v]) {
                    inq[v] = true;
                    q.push(v);
                }
            }
        }
    }
}

int min_cost_flow(int N, vector<Edge> edges, int K, int s, int t) {
    adj.assign(N, vector<int>());
    cost.assign(N, vector<int>(N, 0));
    capacity.assign(N, vector<int>(N, 0));
    for (Edge e : edges) {
        adj[e.from].push_back(e.to);
        adj[e.to].push_back(e.from);
        cost[e.from][e.to] = e.cost;
        cost[e.to][e.from] = -e.cost;
        capacity[e.from][e.to] = e.capacity;
    }

    int flow = 0;
    int cost = 0;
    vector<int> d, p;
    while (flow < K) {
        shortest_paths(N, s, d, p);
        if (d[t] == INF)
            break;
        
        // tìm luồng cực đại trên đường đi đó
        int f = K - flow;
        int cur = t;
        while (cur != s) {
            f = min(f, capacity[p[cur]][cur]);
            cur = p[cur];
        }

        // áp dụng luồng
        flow += f;
        cost += f * d[t];
        cur = t;
        while (cur != s) {
            capacity[p[cur]][cur] -= f;
            capacity[cur][p[cur]] += f;
            cur = p[cur];
        }
    }

    if (flow < K)
        return -1;
    else
        return cost;
}
```

## Bài tập { #practice-problems }

* [CSES - Task Assignment](https://cses.fi/problemset/task/2129)
* [CSES - Grid Puzzle II](https://cses.fi/problemset/task/2131)
* [AtCoder - Dream Team](https://atcoder.jp/contests/abc247/tasks/abc247_g)
