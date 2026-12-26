---
tags:
  - Translated
e_maxx_link: connected_components
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/search-for-connected-components.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Tìm các thành phần liên thông trong đồ thị

Cho một đồ thị vô hướng $G$ có $n$ nút và $m$ cạnh. Yêu cầu là tìm tất cả các thành phần liên thông trong nó, tức là một số nhóm đỉnh sao cho trong mỗi nhóm, mỗi đỉnh đều có thể đến được từ đỉnh khác, và không có đường đi nào giữa các nhóm khác nhau.

## Thuật toán giải bài toán

* Để giải bài toán, ta có thể dùng Tìm kiếm theo chiều sâu hoặc Tìm kiếm theo chiều rộng.

* Thực tế, ta sẽ thực hiện một chuỗi các vòng DFS: Vòng đầu tiên sẽ bắt đầu từ nút đầu tiên và tất cả các nút trong thành phần liên thông đầu tiên sẽ được duyệt qua (tìm thấy). Sau đó ta tìm nút chưa được thăm đầu tiên trong số các nút còn lại, và chạy Tìm kiếm theo chiều sâu trên nó, qua đó tìm thành phần liên thông thứ hai. Cứ thế, cho đến khi tất cả các nút được thăm.

* Tổng thời gian chạy tiệm cận của thuật toán này là $O(n + m)$: Thực tế, thuật toán này sẽ không chạy trên cùng một đỉnh hai lần, nghĩa là mỗi cạnh sẽ được nhìn thấy đúng hai lần (ở một đầu và ở đầu kia).

## Cài đặt

``` cpp
int n;
vector<vector<int>> adj;
vector<bool> used;
vector<int> comp;

void dfs(int v) {
    used[v] = true;
    comp.push_back(v);
    for (int u : adj[v]) {
        if (!used[u])
            dfs(u);
    }
}

void find_comps() {
    used.assign(n, false);
    for (int v = 0; v < n; ++v) {
        if (!used[v]) {
            comp.clear();
            dfs(v);
            cout << "Component:" ;
            for (int u : comp)
                cout << ' ' << u;
            cout << endl ;
        }
    }
}
```

* Hàm quan trọng nhất được dùng là `find_comps()` — nó tìm và hiển thị các thành phần liên thông của đồ thị.

* Đồ thị được lưu dưới dạng danh sách kề, tức `adj[v]` chứa danh sách các đỉnh có cạnh từ đỉnh `v`.

* Vector `comp` chứa danh sách các nút trong thành phần liên thông hiện tại.

## Cài đặt lặp của mã

Hàm đệ quy sâu nói chung là xấu.
Mỗi lời gọi đệ quy sẽ chiếm một chút bộ nhớ trên ngăn xếp, và theo mặc định chương trình chỉ có một lượng bộ nhớ ngăn xếp giới hạn.
Vì vậy khi bạn thực hiện DFS đệ quy trên đồ thị liên thông có hàng triệu nút, bạn có thể gặp tràn ngăn xếp (stack overflow).

Luôn có thể chuyển một chương trình đệ quy thành chương trình lặp, bằng cách tự duy trì một cấu trúc dữ liệu ngăn xếp.
Vì cấu trúc dữ liệu này được cấp phát trên heap, sẽ không xảy ra tràn ngăn xếp.

```cpp
int n;
vector<vector<int>> adj;
vector<bool> used;
vector<int> comp;

void dfs(int v) {
    stack<int> st;
    st.push(v);
    
    while (!st.empty()) {
        int curr = st.top();
        st.pop();
        if (!used[curr]) {
            used[curr] = true;
            comp.push_back(curr);
            for (int i = adj[curr].size() - 1; i >= 0; i--) {
                st.push(adj[curr][i]);
            }
        }
    }
}

void find_comps() {
    used.assign(n, false);
    for (int v = 0; v < n ; ++v) {
        if (!used[v]) {
            comp.clear();
            dfs(v);
            cout << "Component:" ;
            for (int u : comp)
                cout << ' ' << u;
            cout << endl ;
        }
    }
}
```

## Bài tập
 - [SPOJ: CT23E](http://www.spoj.com/problems/CT23E/)
 - [CODECHEF: GERALD07](https://www.codechef.com/MARCH14/problems/GERALD07)
 - [CSES : Building Roads](https://cses.fi/problemset/task/1666)
