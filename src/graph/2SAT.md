---
tags:
  - Translated
e_maxx_link: 2_sat
---

# 2-SAT { #2-sat }

SAT (bài toán thỏa mãn Boolean — Boolean satisfiability problem) là bài toán gán giá trị Boolean cho các biến để thỏa mãn một công thức Boolean cho trước.
Công thức Boolean thường được cho ở dạng CNF (dạng chuẩn hội — conjunctive normal form), tức là một phép hội của nhiều mệnh đề, trong đó mỗi mệnh đề là một phép tuyển của các literal (biến hoặc phủ định của biến).
2-SAT (bài toán thỏa mãn với 2 literal — 2-satisfiability) là một trường hợp hạn chế của bài toán SAT, trong 2-SAT mỗi mệnh đề có đúng hai literal.
Đây là một ví dụ của bài toán 2-SAT như vậy.
Tìm một phép gán cho $a, b, c$ sao cho công thức sau đúng:

$$(a \lor \lnot b) \land (\lnot a \lor b) \land (\lnot a \lor \lnot b) \land (a \lor \lnot c)$$

SAT là NP-đầy đủ, không có lời giải hiệu quả nào được biết đến.
Tuy nhiên 2-SAT có thể được giải hiệu quả trong $O(n + m)$, trong đó $n$ là số biến và $m$ là số mệnh đề.

## Thuật toán: { #algorithm }

Trước tiên ta cần đưa bài toán về một dạng khác, gọi là dạng kéo theo (implicative normal form).
Lưu ý rằng biểu thức $a \lor b$ tương đương với $\lnot a \Rightarrow b \land \lnot b \Rightarrow a$ (nếu một trong hai biến sai, thì biến kia phải đúng).

Giờ ta xây dựng một đồ thị có hướng của các suy luận này:
với mỗi biến $x$ sẽ có hai đỉnh $v_x$ và $v_{\lnot x}$.
Các cạnh sẽ tương ứng với các suy luận.

Xem ví dụ ở dạng 2-CNF:

$$(a \lor \lnot b) \land (\lnot a \lor b) \land (\lnot a \lor \lnot b) \land (a \lor \lnot c)$$

Đồ thị có hướng sẽ chứa các đỉnh và cạnh sau:

$$\begin{array}{cccc}
\lnot a \Rightarrow \lnot b & a \Rightarrow b & a \Rightarrow \lnot b & \lnot a \Rightarrow \lnot c\\
b \Rightarrow a & \lnot b \Rightarrow \lnot a & b \Rightarrow \lnot a & c \Rightarrow a
\end{array}$$

Có thể thấy đồ thị suy luận trong hình sau:

<div style="text-align: center;">
  <img src="2SAT.png" alt="Implication Graph of 2-SAT example">
</div>

Đáng chú ý là tính chất của đồ thị suy luận:
nếu có cạnh $a \Rightarrow b$, thì cũng có cạnh $\lnot b \Rightarrow \lnot a$.

Cũng lưu ý rằng, nếu $x$ đến được từ $\lnot x$, và $\lnot x$ đến được từ $x$, thì bài toán không có nghiệm.
Bất kể ta chọn giá trị gì cho biến $x$, nó sẽ luôn dẫn đến mâu thuẫn — nếu $x$ được gán $\text{true}$ thì suy luận nói cho ta biết $\lnot x$ cũng phải là $\text{true}$ và ngược lại.
Hóa ra, điều kiện này không chỉ cần thiết mà còn đủ.
Ta sẽ chứng minh điều này trong vài đoạn bên dưới.
Trước tiên nhắc lại, nếu một đỉnh đến được từ đỉnh thứ hai, và đỉnh thứ hai đến được từ đỉnh thứ nhất, thì hai đỉnh này nằm trong cùng một thành phần liên thông mạnh.
Do đó ta có thể phát biểu tiêu chuẩn cho sự tồn tại của nghiệm như sau:

Để bài toán 2-SAT này có nghiệm, điều kiện cần và đủ là với mọi biến $x$, hai đỉnh $x$ và $\lnot x$ nằm trong các thành phần liên thông mạnh khác nhau của đồ thị suy luận.

Tiêu chuẩn này có thể được kiểm tra trong thời gian $O(n + m)$ bằng cách tìm tất cả các thành phần liên thông mạnh.

Hình sau cho thấy tất cả các thành phần liên thông mạnh của ví dụ.
Như ta dễ dàng kiểm tra, không thành phần nào trong bốn thành phần chứa đồng thời một đỉnh $x$ và phủ định $\lnot x$ của nó, do đó ví dụ này có nghiệm.
Ta sẽ học cách tính một phép gán hợp lệ trong các đoạn tiếp theo, nhưng chỉ để minh họa, nghiệm $a = \text{false}$, $b = \text{false}$, $c = \text{false}$ được đưa ra.

<div style="text-align: center;">
  <img src="2SAT_SCC.png" alt="Strongly Connected Components of the 2-SAT example">
</div>

Giờ ta xây dựng thuật toán tìm nghiệm của bài toán 2-SAT với giả định rằng nghiệm tồn tại.

Lưu ý rằng, mặc dù nghiệm tồn tại, vẫn có thể xảy ra $\lnot x$ đến được từ $x$ trong đồ thị suy luận, hoặc (nhưng không đồng thời) $x$ đến được từ $\lnot x$.
Trong trường hợp đó, việc chọn $\text{true}$ hay $\text{false}$ cho $x$ sẽ dẫn đến mâu thuẫn, còn chọn giá trị kia thì không.
Hãy học cách chọn một giá trị sao cho ta không tạo ra mâu thuẫn.

Ta sắp xếp các thành phần liên thông mạnh theo thứ tự tô pô (tức $\text{comp}[v] \le \text{comp}[u]$ nếu có đường đi từ $v$ đến $u$) và gọi $\text{comp}[v]$ là chỉ số của thành phần liên thông mạnh chứa đỉnh $v$.
Khi đó, nếu $\text{comp}[x] < \text{comp}[\lnot x]$ ta gán $x$ là $\text{false}$, và gán $\text{true}$ trong trường hợp còn lại.

Chứng minh rằng với phép gán biến này ta không đi đến mâu thuẫn.
Giả sử $x$ được gán $\text{true}$.
Trường hợp kia chứng minh tương tự.

Trước tiên chứng minh rằng đỉnh $x$ không thể đến được đỉnh $\lnot x$.
Vì ta gán $\text{true}$ nên chỉ số của thành phần liên thông mạnh chứa $x$ phải lớn hơn chỉ số của thành phần chứa $\lnot x$.
Điều này nghĩa là $\lnot x$ nằm bên trái thành phần chứa $x$, và đỉnh sau không thể đến được đỉnh trước.

Thứ hai chứng minh rằng không tồn tại biến $y$ nào đó sao cho hai đỉnh $y$ và $\lnot y$ đều đến được từ $x$ trong đồ thị suy luận.
Điều này sẽ gây mâu thuẫn, vì $x = \text{true}$ kéo theo $y = \text{true}$ và $\lnot y = \text{true}$.
Chứng minh bằng phản chứng.
Giả sử $y$ và $\lnot y$ đều đến được từ $x$, thì theo tính chất của đồ thị suy luận $\lnot x$ đến được từ cả $y$ lẫn $\lnot y$.
Theo tính bắc cầu suy ra $\lnot x$ đến được từ $x$, mâu thuẫn với giả thiết.

Vậy ta đã xây dựng một thuật toán tìm các giá trị cần thiết của biến với giả định rằng với mọi biến $x$, hai đỉnh $x$ và $\lnot x$ nằm trong các thành phần liên thông mạnh khác nhau.
Ở trên đã chứng minh tính đúng đắn của thuật toán này.
Do đó ta đồng thời chứng minh tiêu chuẩn cho sự tồn tại nghiệm nêu trên.

## Cài đặt: { #implementation }

Giờ ta có thể cài đặt toàn bộ thuật toán.
Trước tiên xây dựng đồ thị suy luận và tìm tất cả các thành phần liên thông mạnh.
Việc này có thể làm bằng thuật toán Kosaraju trong thời gian $O(n + m)$.
Trong lần duyệt thứ hai của đồ thị, thuật toán Kosaraju thăm các thành phần liên thông mạnh theo thứ tự tô pô, do đó dễ dàng tính $\text{comp}[v]$ cho mỗi đỉnh $v$.

Sau đó ta có thể chọn phép gán của $x$ bằng cách so sánh $\text{comp}[x]$ và $\text{comp}[\lnot x]$.
Nếu $\text{comp}[x] = \text{comp}[\lnot x]$ ta trả về $\text{false}$ để báo hiệu không tồn tại phép gán hợp lệ thỏa mãn bài toán 2-SAT.

Dưới đây là cài đặt lời giải bài toán 2-SAT cho đồ thị suy luận $adj$ đã xây dựng sẵn và đồ thị chuyển vị $adj^{\intercal}$ (trong đó hướng của mỗi cạnh bị đảo ngược).
Trong đồ thị, các đỉnh có chỉ số $2k$ và $2k+1$ là hai đỉnh tương ứng với biến $k$, trong đó $2k+1$ tương ứng với biến bị phủ định.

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
        auto expected = vector<bool>{true, false, true};
        assert(solver.assignment == expected);
    }
};
```

## Bài tập luyện tập { #practice-problems }
 * [Codeforces: The Door Problem](http://codeforces.com/contest/776/problem/D)
 * [Kattis: Illumination](https://open.kattis.com/problems/illumination)
 * [UVA: Rectangles](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=3081)
 * [Codeforces : Radio Stations](https://codeforces.com/problemset/problem/1215/F)
 * [CSES : Giant Pizza](https://cses.fi/problemset/task/1684)
 * [Codeforces: +-1](https://codeforces.com/contest/1971/problem/H)
 * [Gym: (C) Colorful Village](https://codeforces.com/gym/104772/problem/C)
 * [POI: Renovation](https://szkopul.edu.pl/problemset/problem/xNjwUvwdHQoQTFBrmyG8vD1O/site/?key=statement)
