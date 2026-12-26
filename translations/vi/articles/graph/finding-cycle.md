---
title: Kiểm tra đồ thị không chu trình và tìm chu trình trong $O(M)$
tags:
  - Translated
e_maxx_link: finding_cycle
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/finding-cycle.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Kiểm tra đồ thị không chu trình và tìm chu trình trong $O(M)$

Xét một đồ thị có hướng hoặc vô hướng không có vòng lặp và cạnh song song. Ta phải kiểm tra xem nó có không chu trình không, và nếu không, thì tìm một chu trình bất kỳ.

Ta có thể giải bài toán này bằng [Tìm kiếm theo chiều sâu](depth-first-search.md) trong $O(M)$, trong đó $M$ là số cạnh. Một đỉnh cô lập không bao giờ nằm trên chu trình, nên chỉ cần bắt đầu tìm kiếm từ tối đa $2M$ đỉnh kề một cạnh. Cài đặt dưới đây đơn giản duyệt qua tất cả các đỉnh, điều này thêm một hạng $O(N)$ mà bản thân thuật toán không cần.

## Thuật toán

Ta sẽ chạy một chuỗi DFS trong đồ thị. Ban đầu tất cả các đỉnh được tô màu trắng (0). Từ mỗi đỉnh chưa được thăm (trắng), bắt đầu DFS, đánh dấu nó xám (1) khi vào và đánh dấu nó đen (2) khi thoát. Nếu DFS đi đến một đỉnh xám, thì ta đã tìm được chu trình (nếu đồ thị vô hướng, cạnh đến cha không được xét).
Bản thân chu trình có thể được tái dựng bằng mảng cha.

## Cài đặt

Dưới đây là cài đặt cho đồ thị có hướng.

```cpp
int n;
vector<vector<int>> adj;
vector<char> color;
vector<int> parent;
int cycle_start, cycle_end;

bool dfs(int v) {
    color[v] = 1;
    for (int u : adj[v]) {
        if (color[u] == 0) {
            parent[u] = v;
            if (dfs(u))
                return true;
        } else if (color[u] == 1) {
            cycle_end = v;
            cycle_start = u;
            return true;
        }
    }
    color[v] = 2;
    return false;
}

void find_cycle() {
    color.assign(n, 0);
    parent.assign(n, -1);
    cycle_start = -1;

    for (int v = 0; v < n; v++) {
        if (color[v] == 0 && dfs(v))
            break;
    }

    if (cycle_start == -1) {
        cout << "Acyclic" << endl;
    } else {
        vector<int> cycle;
        cycle.push_back(cycle_start);
        for (int v = cycle_end; v != cycle_start; v = parent[v])
            cycle.push_back(v);
        cycle.push_back(cycle_start);
        reverse(cycle.begin(), cycle.end());

        cout << "Cycle found: ";
        for (int v : cycle)
            cout << v << " ";
        cout << endl;
    }
}
```

Dưới đây là cài đặt cho đồ thị vô hướng.
Lưu ý rằng trong phiên bản vô hướng, nếu một đỉnh `v` được tô màu đen, nó sẽ không bao giờ được DFS thăm lại.
Điều này là vì ta đã duyệt qua tất cả các cạnh liên thông của `v` khi ta thăm nó lần đầu.
Thành phần liên thông chứa `v` (sau khi xóa cạnh giữa `v` và cha của nó) phải là một cây, nếu DFS đã hoàn thành việc xử lý `v` mà không tìm thấy chu trình.
Vậy ta thậm chí không cần phân biệt giữa trạng thái xám và đen.
Do đó ta có thể chuyển vector ký tự `color` thành vector boolean `visited`.

```cpp
int n;
vector<vector<int>> adj;
vector<bool> visited;
vector<int> parent;
int cycle_start, cycle_end;

bool dfs(int v, int par) { // passing vertex and its parent vertex
    visited[v] = true;
    for (int u : adj[v]) {
        if(u == par) continue; // skipping edge to parent vertex
        if (visited[u]) {
            cycle_end = v;
            cycle_start = u;
            return true;
        }
        parent[u] = v;
        if (dfs(u, parent[u]))
            return true;
    }
    return false;
}

void find_cycle() {
    visited.assign(n, false);
    parent.assign(n, -1);
    cycle_start = -1;

    for (int v = 0; v < n; v++) {
        if (!visited[v] && dfs(v, parent[v]))
            break;
    }

    if (cycle_start == -1) {
        cout << "Acyclic" << endl;
    } else {
        vector<int> cycle;
        cycle.push_back(cycle_start);
        for (int v = cycle_end; v != cycle_start; v = parent[v])
            cycle.push_back(v);
        cycle.push_back(cycle_start);

        cout << "Cycle found: ";
        for (int v : cycle)
            cout << v << " ";
        cout << endl;
    }
}
```
### Bài tập:

- [AtCoder : Reachability in Functional Graph](https://atcoder.jp/contests/abc357/tasks/abc357_e)
- [CSES : Round Trip](https://cses.fi/problemset/task/1669)
- [CSES : Round Trip II](https://cses.fi/problemset/task/1678/)
