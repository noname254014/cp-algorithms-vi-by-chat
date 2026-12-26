---
tags:
  - Translated
e_maxx_link: 2_sat
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/2SAT.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# 2-SAT {#2-sat}

SAT (Bài toán thỏa mãn Boolean) là bài toán gán giá trị Boolean cho các biến để thỏa mãn một công thức Boolean nhất định.
Công thức Boolean thường sẽ được đưa ra ở dạng CNF (dạng liên hợp chuẩn), là sự kết hợp của nhiều mệnh đề, trong đó mỗi mệnh đề là sự phân tách của các chữ (biến hoặc phủ định của biến).
2-SAT (2-satisfiability) là một hạn chế của bài toán SAT, trong 2-SAT mỗi mệnh đề đều có đúng hai chữ.
Đây là một ví dụ về vấn đề 2-SAT như vậy.
Tìm phép gán của $a, b, c$ sao cho công thức sau là đúng:

$$(a \lor \lnot b) \land (\lnot a \lor b) \land (\lnot a \lor \lnot b) \land (a \lor \lnot c)$$

SAT là NP hoàn chỉnh, chưa có giải pháp hiệu quả nào cho nó.
Tuy nhiên, 2-SAT có thể được giải một cách hiệu quả trong $O(n + m)$ trong đó $n$ là số biến và $m$ là số mệnh đề.

## Thuật toán: {#algorithm}

Đầu tiên chúng ta cần chuyển bài toán sang một dạng khác, gọi là dạng chuẩn tắc ẩn ý.
Lưu ý rằng biểu thức $a \lor b$ tương đương với $\lnot a \Rightarrow b \land \lnot b \Rightarrow a$ (nếu một trong hai biến sai thì biến còn lại phải đúng).

Bây giờ chúng tôi xây dựng đồ thị có hướng với những hàm ý sau:
với mỗi biến $x$ sẽ có hai đỉnh $v_x$ và $v_{\lnot x}$.
Các cạnh sẽ tương ứng với các hàm ý.

Hãy xem ví dụ ở dạng 2-CNF:

$$(a \lor \lnot b) \land (\lnot a \lor b) \land (\lnot a \lor \lnot b) \land (a \lor \lnot c)$$

đồ thị được định hướng sẽ chứa các đỉnh và cạnh sau:

$$\begin{mảng}{cccc}
\lnot a \Rightarrow \lnot b & a \Rightarrow b & a \Rightarrow \lnot b & \lnot a \Rightarrow \lnot c\\
b \Rightarrow a & \lnot b \Rightarrow \lnot a & b \Rightarrow \lnot a & c \Rightarrow a
\end{mảng}$$

Bạn có thể thấy hàm ý đồ thị trong hình ảnh sau:

<div style="text-align: center;">
<img src="2SAT.png" alt="Hàm ý đồ thị của ví dụ 2-SAT">
</div>

Điều đáng chú ý là tính chất của hàm ý đồ thị:
nếu có cạnh $a \Rightarrow b$ thì cũng có cạnh $\lnot b \Rightarrow \lnot a$.

Cũng lưu ý rằng nếu $x$ có thể truy cập được từ $\lnot x$ và $\lnot x$ có thể truy cập được từ $x$ thì vấn đề không có giải pháp.
Bất kể giá trị nào chúng ta chọn cho biến $x$, nó sẽ luôn dẫn đến mâu thuẫn - nếu $x$ được gán $\text{true}$ thì hàm ý cho chúng ta biết rằng $\lnot x$ cũng phải là $\text{true}$ và ngược lại.
Hóa ra, điều kiện này không chỉ cần mà còn đủ.
Chúng tôi sẽ chứng minh điều này trong một vài đoạn dưới đây.
Nhớ lại lần đầu tiên, nếu một đỉnh có thể tiếp cận được từ đỉnh thứ hai và đỉnh thứ hai có thể tiếp cận được từ đỉnh thứ nhất, thì hai đỉnh này nằm trong cùng một thành phần liên thông mạnh.
Do đó ta có thể xây dựng tiêu chuẩn cho sự tồn tại nghiệm như sau:

Để bài toán 2-SAT này có lời giải, điều cần và đủ là đối với bất kỳ biến $x$ nào, các đỉnh $x$ và $\lnot x$ nằm trong các thành phần liên thông mạnh khác nhau của hàm ý đồ thị.

Tiêu chí này có thể được xác minh trong thời gian $O(n + m)$ bằng cách tìm tất cả các thành phần được kết nối mạnh.

Hình ảnh sau đây hiển thị tất cả các thành phần được kết nối mạnh mẽ cho ví dụ.
Vì chúng ta có thể kiểm tra dễ dàng, cả bốn thành phần đều không chứa đỉnh $x$ và phủ định của nó là $\lnot x$, do đó ví dụ này có nghiệm.
Trong các đoạn tiếp theo, chúng ta sẽ tìm hiểu cách tính một phép gán hợp lệ, nhưng chỉ nhằm mục đích minh họa, nghiệm $a = \text{false}$, $b = \text{false}$, $c = \text{false}$ đã được đưa ra.

<div style="text-align: center;">
<img src="2SAT_SCC.png" alt="Các thành phần được kết nối mạnh mẽ của ví dụ 2-SAT">
</div>

Bây giờ chúng ta xây dựng thuật toán tìm lời giải của bài toán 2-SAT trên giả định rằng lời giải đó tồn tại.

Lưu ý rằng, mặc dù thực tế là giải pháp này tồn tại, nhưng có thể xảy ra trường hợp $\lnot x$ có thể truy cập được từ $x$ theo hàm ý đồ thị, hoặc (nhưng không đồng thời) $x$ có thể truy cập được từ $\lnot x$.
Trong trường hợp đó, việc lựa chọn $\text{true}$ hoặc $\text{false}$ cho $x$ sẽ dẫn đến mâu thuẫn, trong khi lựa chọn còn lại thì không.
Hãy học cách chọn một giá trị sao cho chúng ta không tạo ra mâu thuẫn.

Chúng ta hãy sắp xếp các thành phần liên thông mạnh theo thứ tự tôpô (tức là $\text{comp}[v] \le \text{comp}[u]$ nếu có đường đi từ $v$ đến $u$) và đặt $\text{comp}[v]$ biểu thị chỉ số của thành phần liên thông mạnh mà đỉnh $v$ thuộc về.
Sau đó, nếu $\text{comp}[x] < \text{comp}[\lnot x]$, chúng tôi gán $x$ với $\text{false}$ và $\text{true}$ nếu ngược lại.

Hãy để chúng tôi chứng minh rằng với việc gán các biến này, chúng tôi không đi đến mâu thuẫn.
Giả sử $x$ được gán với $\text{true}$.
Trường hợp còn lại có thể chứng minh tương tự.

Đầu tiên chúng ta chứng minh rằng đỉnh $x$ không thể chạm tới đỉnh $\lnot x$.
Bởi vì chúng tôi đã chỉ định $\text{true}$ nên nó phải cho rằng chỉ số của thành phần được kết nối mạnh của $x$ lớn hơn chỉ số của thành phần của $\lnot x$.
Điều này có nghĩa là $\lnot x$ nằm ở bên trái của thành phần chứa $x$ và đỉnh sau không thể chạm tới đỉnh đầu tiên.

Thứ hai, chúng ta chứng minh rằng không tồn tại biến $y$, sao cho các đỉnh $y$ và $\lnot y$ đều có thể truy cập được từ $x$ trong hàm ý đồ thị.
Điều này sẽ gây ra mâu thuẫn, vì $x = \text{true}$ ngụ ý rằng $y = \text{true}$ và $\lnot y = \text{true}$.
Hãy chứng minh điều này bằng phản chứng.
Giả sử rằng $y$ và $\lnot y$ đều có thể truy cập được từ $x$, thì theo thuộc tính ngụ ý đồ thị $\lnot x$ đều có thể truy cập được từ cả $y$ và $\lnot y$.
Bằng tính bắc cầu, kết quả là $\lnot x$ có thể truy cập được bằng $x$, điều này mâu thuẫn với giả định.

Vì vậy, chúng tôi đã xây dựng một thuật toán tìm giá trị cần thiết của các biến theo giả định rằng đối với bất kỳ biến $x$ nào, các đỉnh $x$ và $\lnot x$ nằm trong các thành phần liên thông mạnh khác nhau.
Trên đây đã cho thấy tính đúng đắn của thuật toán này.
Do đó, chúng ta đồng thời chứng minh được tiêu chuẩn trên về sự tồn tại nghiệm.

## Thực hiện: {#implementation}

Bây giờ chúng ta có thể thực hiện toàn bộ thuật toán.
Đầu tiên chúng ta xây dựng đồ thị hàm ý và tìm tất cả các thành phần có liên hệ chặt chẽ.
Điều này có thể được thực hiện bằng thuật toán Kosaraju trong thời gian $O(n + m)$.
Trong lần duyệt thứ hai của đồ thị, thuật toán của Kosaraju thăm các thành phần liên thông mạnh theo thứ tự tôpô, do đó có thể dễ dàng tính $\text{comp}[v]$ cho mỗi đỉnh $v$.

Sau đó, chúng ta có thể chọn gán $x$ bằng cách so sánh $\text{comp}[x]$ và $\text{comp}[\lnot x]$.
Nếu $\text{comp}[x] = \text{comp}[\lnot x]$, chúng tôi trả về $\text{false}$ để chỉ ra rằng không tồn tại phép gán hợp lệ thỏa mãn vấn đề 2-SAT.

Dưới đây là cách triển khai giải bài toán 2-SAT cho đồ thị đã được xây dựng của hàm ẩn $adj$ và chuyển vị đồ thị $adj^{\intercal}$ (trong đó hướng của mỗi cạnh bị đảo ngược).
Trong đồ thị các đỉnh có chỉ số $2k$ và $2k+1$ là hai đỉnh tương ứng với biến $k$ với $2k+1$ tương ứng với biến phủ định.

```{.cpp file=2sat}
struct TwoSatSolver {
    int n_vars;
    int n_vertices;
    vector<vector<int>> adj, adj_t;
    vector<bool> used;
    vector<int> order, comp;
    vector<bool> assignment;

    TwoSatSolver(int _n_vars) : n_vars(_n_vars), n_vertices(2 * n_vars), adj(n_vertices), adj_t(n_vertices), used(n_vertices), order(), comp(n_vertices, -1), assignment(n_vars) {
        order.reserve(n_vertices);
    }
    void dfs1(int v) {
        used[v] = true;
        for (int u : adj[v]) {
            if (!used[u])
                dfs1(u);
        }
        order.push_back(v);
    }

    void dfs2(int v, int cl) {
        comp[v] = cl;
        for (int u : adj_t[v]) {
            if (comp[u] == -1)
                dfs2(u, cl);
        }
    }

    bool solve_2SAT() {
        order.clear();
        used.assign(n_vertices, false);
        for (int i = 0; i < n_vertices; ++i) {
            if (!used[i])
                dfs1(i);
        }

        comp.assign(n_vertices, -1);
        for (int i = 0, j = 0; i < n_vertices; ++i) {
            int v = order[n_vertices - i - 1];
            if (comp[v] == -1)
                dfs2(v, j++);
        }

        assignment.assign(n_vars, false);
        for (int i = 0; i < n_vertices; i += 2) {
            if (comp[i] == comp[i + 1])
                return false;
            assignment[i / 2] = comp[i] > comp[i + 1];
        }
        return true;
    }

    void add_disjunction(int a, bool na, int b, bool nb) {
        // na and nb signify whether a and b are to be negated 
        a = 2 * a ^ na;
        b = 2 * b ^ nb;
        int neg_a = a ^ 1;
        int neg_b = b ^ 1;
        adj[neg_a].push_back(b);
        adj[neg_b].push_back(a);
        adj_t[b].push_back(neg_a);
        adj_t[a].push_back(neg_b);
    }

    static void example_usage() {
        TwoSatSolver solver(3); // a, b, c
        solver.add_disjunction(0, false, 1, true);  //     a  v  not b
        solver.add_disjunction(0, true, 1, true);   // not a  v  not b
        solver.add_disjunction(1, false, 2, false); //     b  v      c
        solver.add_disjunction(0, false, 0, false); //     a  v      a
        assert(solver.solve_2SAT() == true);
        auto expected = vector<bool>{{true, false, true}};
        assert(solver.assignment == expected);
    }
};
```

## Vấn đề thực hành {#practice-problems}
 * [Codeforces: Vấn đề về cánh cửa](http://codeforces.com/contest/776/problem/D)
 * [Katis: Chiếu sáng](https://open.kattis.com/problems/illumination)
 * [UVA: Hình chữ nhật](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=3081)
 * [Codeforces : Đài phát thanh](https://codeforces.com/problemset/problem/1215/F)
 * [CSES : Pizza khổng lồ](https://cses.fi/problemset/task/1684)
 * [Lực lượng mã hóa: +-1](https://codeforces.com/contest/1971/problem/H)
 * [Phòng tập: (C) Ngôi làng đầy màu sắc](https://codeforces.com/gym/104772/problem/C)
 * [POI: Đổi mới](https://szkopul.edu.pl/problemset/problem/xNjwUvwdHQoQTFBrmyG8vD1O/site/?key=statement)
