---
tags:
  - Translated
e_maxx_link: assignment_mincostflow
---

# Giải bài toán gán bằng min-cost-flow { #solving-assignment-problem-using-min-cost-flow }

**Bài toán gán (assignment problem)** có hai phát biểu tương đương:

   - Cho một ma trận vuông $A[1..N, 1..N]$, bạn cần chọn $N$ phần tử trong đó sao cho đúng một phần tử được chọn ở mỗi hàng và mỗi cột, và tổng giá trị của các phần tử này là nhỏ nhất.
   - Có $N$ đơn hàng và $N$ máy. Chi phí chế tạo trên mỗi máy là đã biết cho mỗi đơn hàng. Chỉ một đơn hàng có thể được thực hiện trên mỗi máy. Yêu cầu gán tất cả các đơn hàng cho các máy sao cho tổng chi phí là nhỏ nhất.

Ở đây ta sẽ xét cách giải bài toán dựa trên thuật toán tìm [luồng chi phí nhỏ nhất (min-cost-flow)](min_cost_flow.md), giải bài toán gán trong $\mathcal{O}(N^3)$.

## Mô tả { #description }

Ta xây dựng một mạng hai phía: có một đỉnh nguồn $S$, một đỉnh thoát $T$, ở phần thứ nhất có $N$ đỉnh (tương ứng với các hàng của ma trận, hay các đơn hàng), ở phần thứ hai cũng có $N$ đỉnh (tương ứng với các cột của ma trận, hay các máy). Giữa mỗi đỉnh $i$ của tập thứ nhất và mỗi đỉnh $j$ của tập thứ hai, ta vẽ một cạnh có băng thông 1 và chi phí $A_{ij}$. Từ đỉnh nguồn $S$ ta vẽ các cạnh đến tất cả các đỉnh $i$ của tập thứ nhất với băng thông 1 và chi phí 0. Ta vẽ một cạnh có băng thông 1 và chi phí 0 từ mỗi đỉnh của tập thứ hai $j$ đến đỉnh thoát $T$.

Ta tìm trong mạng thu được luồng cực đại có chi phí nhỏ nhất. Rõ ràng, giá trị của luồng sẽ là $N$. Hơn nữa, với mỗi đỉnh $i$ của phần thứ nhất tồn tại đúng một đỉnh $j$ của phần thứ hai sao cho luồng $F_{ij}$ = 1. Cuối cùng, đây là một tương ứng một-một giữa các đỉnh của phần thứ nhất và các đỉnh của phần thứ hai, đó chính là lời giải của bài toán (vì luồng tìm được có chi phí nhỏ nhất, nên tổng chi phí của các cạnh được chọn sẽ là nhỏ nhất có thể, đây là tiêu chí tối ưu).

Độ phức tạp của cách giải này phụ thuộc vào thuật toán mà ta dùng để tìm luồng cực đại chi phí nhỏ nhất. Độ phức tạp sẽ là $\mathcal{O}(N^3)$ khi dùng [Dijkstra](dijkstra.md) hoặc $\mathcal{O}(N^4)$ khi dùng [Bellman-Ford](bellman_ford.md). Điều này là do luồng có kích thước $O(N)$ và mỗi vòng lặp của thuật toán Dijkstra có thể thực hiện trong $O(N^2)$, trong khi với Bellman-Ford là $O(N^3)$.

## Cài đặt { #implementation }

Cài đặt đưa ra ở đây khá dài, có lẽ có thể rút gọn đáng kể.
Nó dùng thuật toán [SPFA](bellman_ford.md) để tìm đường đi ngắn nhất.

```cpp
const int INF = 1000 * 1000 * 1000;

vector<int> assignment(vector<vector<int>> a) {
    int n = a.size();
    int m = n * 2 + 2;
    vector<vector<int>> f(m, vector<int>(m));
    int s = m - 2, t = m - 1;
    int cost = 0;
    while (true) {
        vector<int> dist(m, INF);
        vector<int> p(m);
        vector<bool> inq(m, false);
        queue<int> q;
        dist[s] = 0;
        p[s] = -1;
        q.push(s);
        while (!q.empty()) {
            int v = q.front();
            q.pop();
            inq[v] = false;
            if (v == s) {
                for (int i = 0; i < n; ++i) {
                    if (f[s][i] == 0) {
                        dist[i] = 0;
                        p[i] = s;
                        inq[i] = true;
                        q.push(i);
                    }
                }
            } else {
                if (v < n) {
                    for (int j = n; j < n + n; ++j) {
                        if (f[v][j] < 1 && dist[j] > dist[v] + a[v][j - n]) {
                            dist[j] = dist[v] + a[v][j - n];
                            p[j] = v;
                            if (!inq[j]) {
                                q.push(j);
                                inq[j] = true;
                            }
                        }
                    }
                } else {
                    for (int j = 0; j < n; ++j) {
                        if (f[v][j] < 0 && dist[j] > dist[v] - a[j][v - n]) {
                            dist[j] = dist[v] - a[j][v - n];
                            p[j] = v;
                            if (!inq[j]) {
                                q.push(j);
                                inq[j] = true;
                            }
                        }
                    }
                }
            }
        }

        int curcost = INF;
        for (int i = n; i < n + n; ++i) {
            if (f[i][t] == 0 && dist[i] < curcost) {
                curcost = dist[i];
                p[t] = i;
            }
        }
        if (curcost == INF)
            break;
        cost += curcost;
        for (int cur = t; cur != -1; cur = p[cur]) {
            int prev = p[cur];
            if (prev != -1)
                f[cur][prev] = -(f[prev][cur] = 1);
        }
    }

    vector<int> answer(n);
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            if (f[i][j + n] == 1)
                answer[i] = j;
        }
    }
    return answer;
}
```
