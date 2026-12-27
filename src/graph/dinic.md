---
tags:
  - Translated
e_maxx_link: dinic
---

# Luồng cực đại — Thuật toán Dinic { #maximum-flow-dinics-algorithm }

Thuật toán Dinic giải bài toán luồng cực đại trong $O(V^2E)$. Bài toán luồng cực đại được định nghĩa trong bài [Luồng cực đại — Ford-Fulkerson và Edmonds-Karp](edmonds_karp.md). Thuật toán này được Yefim Dinitz khám phá vào năm 1970.

## Các định nghĩa { #definitions }

Một **mạng dư** (residual network) $G^R$ của mạng $G$ là một mạng chứa hai cạnh cho mỗi cạnh $(v, u)\in G$:<br>

- $(v, u)$ với sức chứa $c_{vu}^R = c_{vu} - f_{vu}$
- $(u, v)$ với sức chứa $c_{uv}^R = f_{vu}$

Một **luồng chặn** (blocking flow) của một mạng nào đó là một luồng sao cho mọi đường đi từ $s$ đến $t$ chứa ít nhất một cạnh bị bão hòa bởi luồng này. Lưu ý rằng một luồng chặn không nhất thiết là cực đại.

Một **mạng phân tầng** (layered network) của mạng $G$ là một mạng được xây dựng theo cách sau. Trước tiên, với mỗi đỉnh $v$ ta tính $level[v]$ — đường đi ngắn nhất (không trọng số) từ $s$ đến đỉnh này chỉ dùng các cạnh có sức chứa dương. Sau đó ta chỉ giữ lại các cạnh $(v, u)$ mà $level[v] + 1 = level[u]$. Hiển nhiên, mạng này là không chu trình.

## Thuật toán { #algorithm }

Thuật toán gồm nhiều pha. Ở mỗi pha ta xây dựng mạng phân tầng của mạng dư của $G$. Sau đó ta tìm một luồng chặn tùy ý trong mạng phân tầng và cộng nó vào luồng hiện tại.

## Chứng minh tính đúng đắn { #proof-of-correctness }

Ta sẽ chỉ ra rằng nếu thuật toán kết thúc thì nó tìm được luồng cực đại.

Nếu thuật toán kết thúc, nó không thể tìm được luồng chặn trong mạng phân tầng. Điều đó nghĩa là mạng phân tầng không có đường đi nào từ $s$ đến $t$. Điều đó nghĩa là mạng dư không có đường đi nào từ $s$ đến $t$. Điều đó nghĩa là luồng là cực đại.

## Số pha { #number-of-phases }

Thuật toán kết thúc trong ít hơn $V$ pha. Để chứng minh điều này, trước tiên ta phải chứng minh hai bổ đề.

**Bổ đề 1.** Các khoảng cách từ $s$ đến mỗi đỉnh không giảm sau mỗi vòng lặp, tức là $level_{i+1}[v] \ge level_i[v]$.

**Chứng minh.** Cố định một pha $i$ và một đỉnh $v$. Xét một đường đi ngắn nhất $P$ bất kỳ từ $s$ đến $v$ trong $G_{i+1}^R$. Độ dài của $P$ bằng $level_{i+1}[v]$. Lưu ý rằng $G_{i+1}^R$ chỉ có thể chứa các cạnh từ $G_i^R$ và các cạnh ngược cho các cạnh từ $G_i^R$. Nếu $P$ không có cạnh ngược nào cho $G_i^R$, thì $level_{i+1}[v] \ge level_i[v]$ vì $P$ cũng là một đường đi trong $G_i^R$. Bây giờ, giả sử $P$ có ít nhất một cạnh ngược. Gọi cạnh đầu tiên như vậy là $(u, w)$. Khi đó $level_{i+1}[u] \ge level_i[u]$ (theo trường hợp đầu). Cạnh $(u, w)$ không thuộc $G_i^R$, nên cạnh $(w, u)$ đã bị luồng chặn ảnh hưởng ở vòng lặp trước. Điều đó nghĩa là $level_i[u] = level_i[w] + 1$. Ngoài ra, $level_{i+1}[w] = level_{i+1}[u] + 1$. Từ hai phương trình này và $level_{i+1}[u] \ge level_i[u]$ ta thu được $level_{i+1}[w] \ge level_i[w] + 2$. Bây giờ ta có thể dùng ý tưởng tương tự cho phần còn lại của đường đi.

**Bổ đề 2.** $level_{i+1}[t] > level_i[t]$

**Chứng minh.** Từ bổ đề trước, $level_{i+1}[t] \ge level_i[t]$. Giả sử $level_{i+1}[t] = level_i[t]$. Lưu ý rằng $G_{i+1}^R$ chỉ có thể chứa các cạnh từ $G_i^R$ và các cạnh ngược cho các cạnh từ $G_i^R$. Điều đó nghĩa là tồn tại một đường đi ngắn nhất trong $G_i^R$ không bị luồng chặn cắt đứt. Điều này mâu thuẫn.

Từ hai bổ đề này ta kết luận rằng có ít hơn $V$ pha vì $level[t]$ tăng, nhưng nó không thể lớn hơn $V - 1$.

## Tìm luồng chặn { #finding-blocking-flow }

Để tìm luồng chặn ở mỗi vòng lặp, ta có thể đơn giản thử đẩy luồng bằng DFS từ $s$ đến $t$ trong mạng phân tầng trong khi còn có thể đẩy. Để làm điều này nhanh hơn, ta phải xóa các cạnh không thể dùng để đẩy nữa. Để làm điều này ta có thể giữ một con trỏ trong mỗi đỉnh trỏ đến cạnh tiếp theo có thể được dùng.

Một lần chạy DFS đơn lẻ mất $O(k+V)$ thời gian, trong đó $k$ là số lần tiến con trỏ trong lần chạy này. Cộng dồn trên tất cả các lần chạy, số lần tiến con trỏ không thể vượt quá $E$. Mặt khác, tổng số lần chạy sẽ không vượt quá $E$, vì mỗi lần chạy bão hòa ít nhất một cạnh. Như vậy, tổng thời gian tìm một luồng chặn là $O(VE)$.

## Độ phức tạp { #complexity }

Có ít hơn $V$ pha, nên độ phức tạp tổng là $O(V^2E)$.

## Mạng đơn vị { #unit-networks }

Một **mạng đơn vị** là mạng trong đó với mọi đỉnh ngoại trừ $s$ và $t$ **hoặc cạnh vào hoặc cạnh ra là duy nhất và có sức chứa đơn vị**. Đó chính xác là trường hợp với mạng ta xây để giải bài toán cặp ghép cực đại bằng luồng.

Trên các mạng đơn vị, thuật toán Dinic chạy trong $O(E\sqrt{V})$. Hãy chứng minh điều này.

Thứ nhất, mỗi pha bây giờ chạy trong $O(E)$ vì mỗi cạnh sẽ được xét tối đa một lần.

Thứ hai, giả sử đã có $\sqrt{V}$ pha. Khi đó tất cả các đường đi tăng cường có độ dài $\le\sqrt{V}$ đã được tìm. Gọi $f$ là luồng hiện tại, $f'$ là luồng cực đại. Xét hiệu của chúng $f' - f$. Nó là một luồng trong $G^R$ có giá trị $|f'| - |f|$ và trên mỗi cạnh nó hoặc là $0$ hoặc là $1$. Nó có thể được phân rã thành $|f'| - |f|$ đường đi từ $s$ đến $t$ và có thể có các chu trình. Vì mạng là đơn vị, chúng không thể có các đỉnh chung, nên tổng số đỉnh là $\ge (|f'| - |f|)\sqrt{V}$, nhưng nó cũng $\le V$, nên trong $\sqrt{V}$ vòng lặp nữa ta chắc chắn sẽ tìm được luồng cực đại.

### Mạng sức chứa đơn vị { #unit-capacities-networks }

Trong bối cảnh tổng quát hơn, khi tất cả các cạnh có sức chứa đơn vị, _nhưng số cạnh vào và ra là không bị chặn_, các đường đi không thể có cạnh chung (chứ không phải là không có đỉnh chung). Bằng cách tương tự, điều này cho phép chứng minh cận $\sqrt E$ cho số vòng lặp, do đó thời gian chạy của thuật toán Dinic trên các mạng như vậy nhiều nhất là $O(E \sqrt E)$.

Cuối cùng, cũng có thể chứng minh rằng số pha trên các mạng sức chứa đơn vị không vượt quá $O(V^{2/3})$, cung cấp một ước lượng thay thế $O(EV^{2/3})$ trên các mạng có số cạnh đặc biệt lớn.

## Cài đặt { #implementation }

```{.cpp file=dinic}
struct FlowEdge {
    int v, u;
    long long cap, flow = 0;
    FlowEdge(int v, int u, long long cap) : v(v), u(u), cap(cap) {}
};

struct Dinic {
    const long long flow_inf = 1e18;
    vector<FlowEdge> edges;
    vector<vector<int>> adj;
    int n, m = 0;
    int s, t;
    vector<int> level, ptr;
    queue<int> q;

    Dinic(int n, int s, int t) : n(n), s(s), t(t) {
        adj.resize(n);
        level.resize(n);
        ptr.resize(n);
    }

    void add_edge(int v, int u, long long cap) {
        edges.emplace_back(v, u, cap);
        edges.emplace_back(u, v, 0);
        adj[v].push_back(m);
        adj[u].push_back(m + 1);
        m += 2;
    }

    bool bfs() {
        while (!q.empty()) {
            int v = q.front();
            q.pop();
            for (int id : adj[v]) {
                if (edges[id].cap == edges[id].flow)
                    continue;
                if (level[edges[id].u] != -1)
                    continue;
                level[edges[id].u] = level[v] + 1;
                q.push(edges[id].u);
            }
        }
        return level[t] != -1;
    }

    long long dfs(int v, long long pushed) {
        if (pushed == 0)
            return 0;
        if (v == t)
            return pushed;
        for (int& cid = ptr[v]; cid < (int)adj[v].size(); cid++) {
            int id = adj[v][cid];
            int u = edges[id].u;
            if (level[v] + 1 != level[u])
                continue;
            long long tr = dfs(u, min(pushed, edges[id].cap - edges[id].flow));
            if (tr == 0)
                continue;
            edges[id].flow += tr;
            edges[id ^ 1].flow -= tr;
            return tr;
        }
        return 0;
    }

    long long flow() {
        long long f = 0;
        while (true) {
            fill(level.begin(), level.end(), -1);
            level[s] = 0;
            q.push(s);
            if (!bfs())
                break;
            fill(ptr.begin(), ptr.end(), 0);
            while (long long pushed = dfs(s, flow_inf)) {
                f += pushed;
            }
        }
        return f;
    }
};
```

## Bài tập { #practice-problems }

* [SPOJ: FASTFLOW](https://www.spoj.com/problems/FASTFLOW/)
