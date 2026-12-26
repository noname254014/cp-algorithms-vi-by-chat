---
tags:
  - Translated
e_maxx_link: assignment_mincostflow
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/Assignment-problem-min-flow.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Giải quyết vấn đề phân công bằng cách sử dụng dòng chi phí tối thiểu {#solving-assignment-problem-using-min-cost-flow}

Bài toán gán **** có hai câu lệnh tương đương:

   - Cho ma trận vuông $A[1..N, 1..N]$, bạn cần chọn các phần tử $N$ trong đó sao cho mỗi hàng và cột chọn đúng một phần tử và tổng giá trị của các phần tử này là nhỏ nhất.
   - Có đơn hàng $N$ và máy $N$. Chi phí sản xuất trên mỗi máy được biết cho mỗi đơn hàng.  Chỉ có một đơn hàng có thể được thực hiện trên mỗi máy. Cần phải phân công tất cả các đơn hàng cho các máy để tổng chi phí được giảm thiểu.

Ở đây chúng ta sẽ xem xét lời giải của bài toán dựa trên thuật toán tìm [luồng chi phí tối thiểu (min-cost-flow)](min_cost_flow.md), giải bài toán gán trong $\mathcal{O}(N^3)$.

## Sự miêu tả {#description}

Hãy xây dựng mạng lưới hai bên: có $S$ nguồn, có cống $T$, phần đầu có các đỉnh $N$ (tương ứng với các hàng của ma trận, hoặc thứ tự), phần thứ hai cũng có các đỉnh $N$ (tương ứng với các cột của ma trận, hoặc máy). Giữa mỗi đỉnh $i$ của tập thứ nhất và mỗi đỉnh $j$ của tập thứ hai, chúng ta vẽ một cạnh có băng thông 1 và chi phí $A_{ij}$. Từ nguồn $S$, chúng ta vẽ các cạnh tới tất cả các đỉnh $i$ của tập đầu tiên có băng thông 1 và chi phí 0. Chúng ta vẽ một cạnh có băng thông 1 và chi phí 0 từ mỗi đỉnh của tập thứ hai $j$ tới cống $T$.

Chúng tôi tìm thấy trong mạng kết quả luồng tối đa với chi phí tối thiểu. Rõ ràng, giá trị của luồng sẽ là $N$. Hơn nữa, với mỗi đỉnh $i$ của đoạn thứ nhất, có chính xác một đỉnh $j$ của đoạn thứ hai, sao cho luồng $F_{ij}$ = 1. Cuối cùng, đây là sự tương ứng một-một giữa các đỉnh của đoạn thứ nhất và các đỉnh của phần thứ hai, là nghiệm của bài toán vấn đề (vì luồng tìm được có chi phí tối thiểu nên tổng chi phí của các cạnh được chọn sẽ thấp nhất có thể, đó là tiêu chí tối ưu).

Độ phức tạp của lời giải của bài toán gán này phụ thuộc vào thuật toán thực hiện việc tìm kiếm luồng tối đa với chi phí tối thiểu. Độ phức tạp sẽ là $\mathcal{O}(N^3)$ khi sử dụng [Dijkstra](dijkstra.md) hoặc $\mathcal{O}(N^4)$ khi sử dụng [Bellman-Ford](bellman_ford.md). Điều này là do luồng có kích thước $O(N)$ và mỗi lần lặp của thuật toán Dijkstra có thể được thực hiện trong $O(N^2)$, trong khi đó là $O(N^3)$ đối với Bellman-Ford.

## Thực hiện {#implementation}

Việc triển khai được đưa ra ở đây kéo dài, có thể giảm đáng kể.
Nó sử dụng [thuật toán SPFA](bellman_ford.md) để tìm đường đi ngắn nhất.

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
