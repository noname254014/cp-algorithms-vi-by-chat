---
title: Xóa khỏi một cấu trúc dữ liệu trong $O(T(n)\log n)$
tags:
  - Original
---
# Xóa khỏi một cấu trúc dữ liệu trong $O(T(n)\log n)$ { #deleting-from-a-data-structure-in-otnlog-n }

Giả sử bạn có một cấu trúc dữ liệu cho phép thêm các phần tử trong **đúng** $O(T(n))$.
Bài viết này sẽ mô tả một kỹ thuật cho phép xóa trong $O(T(n)\log n)$ offline.

## Thuật toán { #algorithm }

Mỗi phần tử tồn tại trong cấu trúc dữ liệu trong một số đoạn thời gian giữa các lần thêm và xóa.
Hãy xây dựng một cây đoạn trên các truy vấn.
Mỗi đoạn khi một phần tử nào đó còn sống được tách thành $O(\log n)$ nút của cây.
Hãy đặt mỗi truy vấn khi chúng ta muốn biết điều gì đó về cấu trúc vào lá tương ứng.
Bây giờ để xử lý tất cả các truy vấn chúng ta sẽ chạy một DFS trên cây đoạn.
Khi vào nút chúng ta sẽ thêm tất cả các phần tử nằm bên trong nút này.
Sau đó chúng ta sẽ đi tiếp đến các con của nút này hoặc trả lời các truy vấn (nếu nút là lá).
Khi rời nút, chúng ta phải hoàn tác các lần thêm.
Lưu ý rằng nếu chúng ta thay đổi cấu trúc trong $O(T(n))$ chúng ta có thể hoàn tác các thay đổi trong $O(T(n))$ bằng cách giữ một stack các thay đổi.
Lưu ý rằng các lần hoàn tác phá vỡ độ phức tạp khấu hao.

## Ghi chú { #notes }

Ý tưởng tạo một cây đoạn trên các đoạn khi một thứ gì đó còn sống có thể được dùng không chỉ cho các bài toán cấu trúc dữ liệu.
Xem một số bài tập dưới đây.

## Cài đặt { #implementation }

Cài đặt này dành cho bài toán [kết nối động](https://en.wikipedia.org/wiki/Dynamic_connectivity).
Nó có thể thêm cạnh, xóa cạnh và đếm số thành phần liên thông.

```{.cpp file=dynamic-conn}
struct dsu_save {
    int v, rnkv, u, rnku;

    dsu_save() {}

    dsu_save(int _v, int _rnkv, int _u, int _rnku)
        : v(_v), rnkv(_rnkv), u(_u), rnku(_rnku) {}
};

struct dsu_with_rollbacks {
    vector<int> p, rnk;
    int comps;
    stack<dsu_save> op;

    dsu_with_rollbacks() {}

    dsu_with_rollbacks(int n) {
        p.resize(n);
        rnk.resize(n);
        for (int i = 0; i < n; i++) {
            p[i] = i;
            rnk[i] = 0;
        }
        comps = n;
    }

    int find_set(int v) {
        return (v == p[v]) ? v : find_set(p[v]);
    }

    bool unite(int v, int u) {
        v = find_set(v);
        u = find_set(u);
        if (v == u)
            return false;
        comps--;
        if (rnk[v] > rnk[u])
            swap(v, u);
        op.push(dsu_save(v, rnk[v], u, rnk[u]));
        p[v] = u;
        if (rnk[u] == rnk[v])
            rnk[u]++;
        return true;
    }

    void rollback() {
        if (op.empty())
            return;
        dsu_save x = op.top();
        op.pop();
        comps++;
        p[x.v] = x.v;
        rnk[x.v] = x.rnkv;
        p[x.u] = x.u;
        rnk[x.u] = x.rnku;
    }
};

struct query {
    int v, u;
    bool united;
    query(int _v, int _u) : v(_v), u(_u) {
    }
};

struct QueryTree {
    vector<vector<query>> t;
    dsu_with_rollbacks dsu;
    int T;

    QueryTree() {}

    QueryTree(int _T, int n) : T(_T) {
        dsu = dsu_with_rollbacks(n);
        t.resize(4 * T + 4);
    }

    void add_to_tree(int v, int l, int r, int ul, int ur, query& q) {
        if (ul > ur)
            return;
        if (l == ul && r == ur) {
            t[v].push_back(q);
            return;
        }
        int mid = (l + r) / 2;
        add_to_tree(2 * v, l, mid, ul, min(ur, mid), q);
        add_to_tree(2 * v + 1, mid + 1, r, max(ul, mid + 1), ur, q);
    }

    void add_query(query q, int l, int r) {
        add_to_tree(1, 0, T - 1, l, r, q);
    }

    void dfs(int v, int l, int r, vector<int>& ans) {
        for (query& q : t[v]) {
            q.united = dsu.unite(q.v, q.u);
        }
        if (l == r)
            ans[l] = dsu.comps;
        else {
            int mid = (l + r) / 2;
            dfs(2 * v, l, mid, ans);
            dfs(2 * v + 1, mid + 1, r, ans);
        }
        for (query q : t[v]) {
            if (q.united)
                dsu.rollback();
        }
    }

    vector<int> solve() {
        vector<int> ans(T);
        dfs(1, 0, T - 1, ans);
        return ans;
    }
};
```

## Bài tập { #problems }

- [Codeforces - Connect and Disconnect](https://codeforces.com/gym/100551/problem/A)
- [Codeforces - Addition on Segments](https://codeforces.com/contest/981/problem/E)
- [Codeforces - Extending Set of Points](https://codeforces.com/contest/1140/problem/F)
