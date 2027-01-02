---
tags:
  - Translated
e_maxx_link: ford_bellman
---

# Thuật toán Bellman-Ford { #bellman-ford-algorithm }

**Đường đi ngắn nhất một nguồn với các cạnh trọng số âm**

Giả sử ta được cho một đồ thị có hướng có trọng số $G$ với $n$ đỉnh và $m$ cạnh, và một đỉnh $v$ cho trước. Ta muốn tìm độ dài của các đường đi ngắn nhất từ đỉnh $v$ tới mọi đỉnh khác.

Không giống thuật toán Dijkstra, thuật toán này cũng có thể áp dụng cho các đồ thị chứa cạnh trọng số âm. Tuy nhiên, nếu đồ thị chứa một chu trình trọng số âm, thì rõ ràng đường đi ngắn nhất tới một số đỉnh có thể không tồn tại (do việc độ dài của đường đi ngắn nhất phải bằng âm vô cực); tuy nhiên, thuật toán này có thể được sửa đổi để báo hiệu sự tồn tại của một chu trình trọng số âm, hoặc thậm chí suy ra chính chu trình đó.

Thuật toán mang tên hai nhà khoa học người Mỹ: Richard Bellman và Lester Ford. Ford thực ra đã phát minh thuật toán này năm 1956 trong quá trình nghiên cứu một bài toán toán học khác, bài toán cuối cùng quy về một bài toán con là tìm các đường đi ngắn nhất trong đồ thị, và Ford đã đưa ra phác thảo thuật toán để giải bài toán này. Bellman năm 1958 đã công bố một bài báo chuyên về bài toán tìm đường đi ngắn nhất, và trong bài báo đó ông đã phát biểu rõ ràng thuật toán dưới dạng mà ta biết đến ngày nay.

## Mô tả thuật toán { #description-of-the-algorithm }

Giả sử đồ thị không chứa chu trình trọng số âm nào. Trường hợp có chu trình trọng số âm sẽ được bàn ở mục riêng bên dưới.

Ta sẽ tạo một mảng khoảng cách $d[0 \ldots n-1]$, sau khi thực thi thuật toán sẽ chứa đáp án của bài toán. Ban đầu ta điền nó như sau: $d[v] = 0$, và mọi phần tử khác của $d[ ]$ bằng vô cực $\infty$.

Thuật toán gồm nhiều pha. Mỗi pha quét qua tất cả các cạnh của đồ thị, và thuật toán cố thực hiện **thư giãn** dọc theo mỗi cạnh $(a,b)$ có trọng số $c$. Thư giãn dọc theo các cạnh là một nỗ lực cải thiện giá trị $d[b]$ dùng giá trị $d[a] + c$. Thực tế, điều đó nghĩa là ta đang cố cải thiện đáp án cho đỉnh này dùng cạnh $(a,b)$ và đáp án hiện tại cho đỉnh $a$.

Người ta khẳng định rằng $n-1$ pha của thuật toán là đủ để tính đúng độ dài của tất cả các đường đi ngắn nhất trong đồ thị (một lần nữa, ta tin rằng không tồn tại chu trình trọng số âm). Với các đỉnh không đến được, khoảng cách $d[ ]$ sẽ vẫn bằng vô cực $\infty$.

## Cài đặt { #implementation }

Không giống nhiều thuật toán đồ thị khác, với thuật toán Bellman-Ford, tiện lợi hơn khi biểu diễn đồ thị bằng một danh sách duy nhất gồm tất cả các cạnh (thay vì $n$ danh sách các cạnh — các cạnh từ mỗi đỉnh). Ta bắt đầu cài đặt với một cấu trúc $\rm edge$ để biểu diễn các cạnh. Đầu vào của thuật toán là các số $n$, $m$, danh sách $e$ các cạnh và đỉnh bắt đầu $v$. Tất cả các đỉnh được đánh số từ $0$ tới $n - 1$.

### Cài đặt đơn giản nhất { #the-simplest-implementation }

Hằng số $\rm INF$ ký hiệu số "vô cực" — nó nên được chọn sao cho lớn hơn mọi độ dài đường đi có thể.

```cpp
struct Edge {
    int a, b, cost;
};

int n, m, v;
vector<Edge> edges;
const int INF = 1000000000;

void solve()
{
    vector<int> d(n, INF);
    d[v] = 0;
    for (int i = 0; i < n - 1; ++i)
        for (Edge e : edges)
            if (d[e.a] < INF)
                d[e.b] = min(d[e.b], d[e.a] + e.cost);
    // display d, for example, on the screen
}
```

Phép kiểm tra `if (d[e.a] < INF)` chỉ cần thiết nếu đồ thị chứa cạnh trọng số âm: không có kiểm tra đó sẽ dẫn tới thư giãn từ các đỉnh mà đường đi tới chúng chưa được tìm thấy, và khoảng cách không đúng, kiểu $\infty - 1$, $\infty - 2$ v.v. sẽ xuất hiện.

### Cài đặt tốt hơn { #a-better-implementation }

Thuật toán này có thể được tăng tốc phần nào: thường ta đã có đáp án sau vài pha và không có công việc hữu ích nào trong các pha còn lại, chỉ phí công thăm mọi cạnh. Vậy, hãy giữ một cờ để cho biết có gì đó thay đổi trong pha hiện tại hay không, và nếu ở một pha nào đó không có gì thay đổi, thuật toán có thể dừng. (Tối ưu này không cải thiện hành vi tiệm cận, tức là một số đồ thị vẫn sẽ cần đủ $n-1$ pha, nhưng tăng tốc đáng kể hành vi của thuật toán "trung bình", tức trên các đồ thị ngẫu nhiên.)

Với tối ưu này, nhìn chung không cần thiết phải giới hạn thủ công số pha của thuật toán ở $n-1$ — thuật toán sẽ dừng sau số pha mong muốn.

```cpp
void solve()
{
    vector<int> d(n, INF);
    d[v] = 0;
    for (;;) {
        bool any = false;

        for (Edge e : edges)
            if (d[e.a] < INF)
                if (d[e.b] > d[e.a] + e.cost) {
                    d[e.b] = d[e.a] + e.cost;
                    any = true;
                }

        if (!any)
            break;
    }
    // display d, for example, on the screen
}
```

### Truy xuất đường đi { #retrieving-path }

Bây giờ hãy xét cách sửa đổi thuật toán để nó không chỉ tìm độ dài của các đường đi ngắn nhất, mà còn cho phép tái dựng các đường đi ngắn nhất.

Để làm việc đó, hãy tạo một mảng khác $p[0 \ldots n-1]$, trong đó với mỗi đỉnh ta lưu "đỉnh trước" của nó, tức là đỉnh áp chót trong đường đi ngắn nhất dẫn tới nó. Thực tế, đường đi ngắn nhất tới bất kỳ đỉnh $a$ nào là một đường đi ngắn nhất tới một đỉnh $p[a]$ nào đó, mà ta thêm $a$ vào cuối đường đi.

Lưu ý rằng thuật toán hoạt động trên cùng một logic: nó giả định rằng khoảng cách ngắn nhất tới một đỉnh đã được tính, và cố cải thiện khoảng cách ngắn nhất tới các đỉnh khác từ đỉnh đó. Vì vậy, tại thời điểm cải thiện ta chỉ cần ghi nhớ $p[ ]$, tức là đỉnh mà từ đó sự cải thiện này xảy ra.

Dưới đây là cài đặt Bellman-Ford kèm truy xuất đường đi ngắn nhất tới một đỉnh $t$ cho trước:

```cpp
void solve()
{
    vector<int> d(n, INF);
    d[v] = 0;
    vector<int> p(n, -1);

    for (;;) {
        bool any = false;
        for (Edge e : edges)
            if (d[e.a] < INF)
                if (d[e.b] > d[e.a] + e.cost) {
                    d[e.b] = d[e.a] + e.cost;
                    p[e.b] = e.a;
                    any = true;
                }
        if (!any)
            break;
    }

    if (d[t] == INF)
        cout << "No path from " << v << " to " << t << ".";
    else {
        vector<int> path;
        for (int cur = t; cur != -1; cur = p[cur])
            path.push_back(cur);
        reverse(path.begin(), path.end());

        cout << "Path from " << v << " to " << t << ": ";
        for (int u : path)
            cout << u << ' ';
    }
}
```

Ở đây bắt đầu từ đỉnh $t$, ta đi qua các đỉnh trước cho tới khi đạt tới đỉnh bắt đầu không có đỉnh trước, và lưu tất cả các đỉnh trên đường đi vào danh sách $\rm path$. Danh sách này là một đường đi ngắn nhất từ $v$ tới $t$, nhưng theo thứ tự ngược, nên ta gọi hàm $\rm reverse()$ trên $\rm path$ rồi xuất đường đi.

## Chứng minh thuật toán { #the-proof-of-the-algorithm }

Trước tiên, lưu ý rằng với mọi đỉnh $u$ không đến được thuật toán sẽ hoạt động đúng, nhãn $d[u]$ sẽ vẫn bằng vô cực (vì thuật toán Bellman-Ford sẽ tìm được một đường nào đó tới tất cả các đỉnh đến được từ đỉnh bắt đầu $v$, và phép thư giãn cho tất cả các đỉnh còn lại sẽ không bao giờ xảy ra).

Bây giờ hãy chứng minh khẳng định sau: Sau khi thực thi pha thứ $i$, thuật toán Bellman-Ford tìm đúng tất cả các đường đi ngắn nhất mà số cạnh không vượt quá $i$.

Nói cách khác, với bất kỳ đỉnh $a$ nào hãy ký hiệu $k$ là số cạnh trong đường đi ngắn nhất tới nó (nếu có nhiều đường đi như vậy, có thể lấy bất kỳ). Theo phát biểu này, thuật toán đảm bảo rằng sau pha thứ $k$, đường đi ngắn nhất cho đỉnh $a$ sẽ được tìm thấy.

**Chứng minh**:
Xét một đỉnh $a$ tùy ý mà có đường đi từ đỉnh bắt đầu $v$, và xét một đường đi ngắn nhất tới nó $(p_0=v, p_1, \ldots, p_k=a)$. Trước pha đầu tiên, đường đi ngắn nhất tới đỉnh $p_0 = v$ đã được tìm đúng. Trong pha đầu tiên, cạnh $(p_0,p_1)$ đã được thuật toán kiểm tra, và do đó, khoảng cách tới đỉnh $p_1$ đã được tính đúng sau pha đầu tiên. Lặp lại phát biểu này $k$ lần, ta thấy rằng sau pha thứ $k$, khoảng cách tới đỉnh $p_k = a$ được tính đúng, điều ta muốn chứng minh.

Điều cuối cùng cần lưu ý là bất kỳ đường đi ngắn nhất nào cũng không thể có quá $n - 1$ cạnh. Vì vậy, thuật toán chỉ cần chạy đến pha thứ $(n-1)$ là đủ. Sau đó, được đảm bảo rằng không phép thư giãn nào sẽ cải thiện khoảng cách tới bất kỳ đỉnh nào.

## Trường hợp có chu trình âm { #the-case-of-a-negative-cycle }

Ở mọi nơi phía trên ta xét rằng không có chu trình âm trong đồ thị (chính xác hơn, ta quan tâm tới chu trình âm đến được từ đỉnh bắt đầu $v$, và với các chu trình không đến được thì không có gì trong thuật toán trên thay đổi). Khi có (các) chu trình âm, có thêm các phức tạp liên quan tới việc khoảng cách tới tất cả các đỉnh trong chu trình này, cũng như khoảng cách tới các đỉnh đến được từ chu trình này, không được định nghĩa — chúng phải bằng âm vô cực $(- \infty)$.

<!-- vi:them -->
> **Ghi chú của người dịch:** Nói chính xác hơn, với các đỉnh này không tồn tại đường đi ngắn nhất: càng đi nhiều vòng quanh chu trình âm thì độ dài càng giảm, không có cận dưới. Theo quy ước, người ta gán khoảng cách bằng $-\infty$.
<!-- /vi:them -->

Dễ thấy rằng thuật toán Bellman-Ford có thể thư giãn vô hạn giữa tất cả các đỉnh của chu trình này và các đỉnh đến được từ nó. Vì vậy, nếu không giới hạn số pha ở $n - 1$, thuật toán sẽ chạy vô hạn, liên tục cải thiện khoảng cách của các đỉnh này.

Do đó ta thu được **tiêu chí cho sự tồn tại của một chu trình trọng số âm đến được từ đỉnh nguồn $v$**: sau pha thứ $(n-1)$, nếu ta chạy thuật toán thêm một pha nữa, và nó thực hiện ít nhất một phép thư giãn nữa, thì đồ thị chứa một chu trình trọng số âm đến được từ $v$; ngược lại, chu trình như vậy không tồn tại.

Hơn nữa, nếu tìm thấy chu trình như vậy, thuật toán Bellman-Ford có thể được sửa đổi để nó truy xuất chu trình này dưới dạng chuỗi các đỉnh chứa trong nó. Để làm việc đó, chỉ cần ghi nhớ đỉnh cuối cùng $x$ mà có phép thư giãn trong pha thứ $n$. Đỉnh này hoặc nằm trên một chu trình trọng số âm, hoặc đến được từ nó. Để lấy các đỉnh được đảm bảo nằm trên chu trình âm, bắt đầu từ đỉnh $x$, đi qua các đỉnh trước $n$ lần. Bằng cách này, ta sẽ tới đỉnh $y$, đỉnh được đảm bảo nằm trên chu trình âm. Ta phải đi từ đỉnh này, qua các đỉnh trước, cho tới khi quay lại chính đỉnh $y$ (và điều đó sẽ xảy ra, vì phép thư giãn trong chu trình trọng số âm diễn ra theo vòng tròn).

### Cài đặt: { #implementation_1 }

```cpp
void solve()
{
    vector<int> d(n, INF);
    d[v] = 0;
    vector<int> p(n, -1);
    int x;
    for (int i = 0; i < n; ++i) {
        x = -1;
        for (Edge e : edges)
            if (d[e.a] < INF)
                if (d[e.b] > d[e.a] + e.cost) {
                    d[e.b] = max(-INF, d[e.a] + e.cost);
                    p[e.b] = e.a;
                    x = e.b;
                }
    }

    if (x == -1)
        cout << "No negative cycle from " << v;
    else {
        int y = x;
        for (int i = 0; i < n; ++i)
            y = p[y];

        vector<int> path;
        for (int cur = y;; cur = p[cur]) {
            path.push_back(cur);
            if (cur == y && path.size() > 1)
                break;
        }
        reverse(path.begin(), path.end());

        cout << "Negative cycle: ";
        for (int u : path)
            cout << u << ' ';
    }
}
```

Do sự tồn tại của chu trình âm, với $n$ vòng lặp của thuật toán, các khoảng cách có thể đi xa vào miền âm (tới các số âm cỡ $-n m W$, trong đó $W$ là giá trị tuyệt đối lớn nhất của bất kỳ trọng số nào trong đồ thị). Vì vậy trong mã, ta đã áp dụng các biện pháp bổ sung chống tràn số nguyên như sau:

```cpp
d[e.b] = max(-INF, d[e.a] + e.cost);
```

Cài đặt trên tìm một chu trình âm đến được từ một đỉnh bắt đầu $v$ nào đó; tuy nhiên, thuật toán có thể được sửa đổi để chỉ tìm bất kỳ chu trình âm nào trong đồ thị. Để làm việc đó ta cần đặt tất cả các khoảng cách $d[i]$ về không chứ không phải vô cực — như thể ta đang tìm đường đi ngắn nhất từ tất cả các đỉnh đồng thời; tính hợp lệ của việc phát hiện chu trình âm không bị ảnh hưởng.

Để biết thêm về chủ đề này — xem bài viết riêng, [Tìm chu trình âm trong đồ thị](finding-negative-cycle-in-graph.md).

## Thuật toán đường đi ngắn nhất nhanh hơn (SPFA) { #shortest-path-faster-algorithm-spfa }

SPFA là một cải tiến của thuật toán Bellman-Ford tận dụng việc không phải mọi nỗ lực thư giãn đều thành công.
Ý tưởng chính là tạo một hàng đợi chỉ chứa các đỉnh đã được thư giãn nhưng vẫn có thể thư giãn tiếp các hàng xóm của chúng.
Và bất cứ khi nào có thể thư giãn một hàng xóm nào đó, ta nên đưa nó vào hàng đợi. Thuật toán này cũng có thể được dùng để phát hiện chu trình âm như Bellman-Ford.

Trường hợp xấu nhất của thuật toán này bằng $O(n m)$ của Bellman-Ford, nhưng trong thực tế nó chạy nhanh hơn nhiều và [một số người khẳng định rằng nó chạy thậm chí trong $O(m)$ trung bình](https://en.wikipedia.org/wiki/Shortest_Path_Faster_Algorithm#Average-case_performance). Tuy nhiên hãy cẩn thận, vì thuật toán này là tất định và rất dễ tạo các phản ví dụ khiến thuật toán chạy trong $O(n m)$.

Có một số điều cần lưu ý trong cài đặt, chẳng hạn việc thuật toán chạy mãi nếu có chu trình âm.
Để tránh điều này, có thể tạo một bộ đếm lưu số lần một đỉnh đã được thư giãn và dừng thuật toán ngay khi một đỉnh nào đó được thư giãn lần thứ $n$.
Lưu ý, cũng không có lý do gì để đưa một đỉnh vào hàng đợi nếu nó đã ở trong đó.

```{.cpp file=spfa}
const int INF = 1000000000;
vector<vector<pair<int, int>>> adj;

bool spfa(int s, vector<int>& d) {
    int n = adj.size();
    d.assign(n, INF);
    vector<int> cnt(n, 0);
    vector<bool> inqueue(n, false);
    queue<int> q;

    d[s] = 0;
    q.push(s);
    inqueue[s] = true;
    while (!q.empty()) {
        int v = q.front();
        q.pop();
        inqueue[v] = false;

        for (auto edge : adj[v]) {
            int to = edge.first;
            int len = edge.second;

            if (d[v] + len < d[to]) {
                d[to] = d[v] + len;
                if (!inqueue[to]) {
                    q.push(to);
                    inqueue[to] = true;
                    cnt[to]++;
                    if (cnt[to] >= n)
                        return false;  // negative cycle
                }
            }
        }
    }
    return true;
}
```


## Các bài toán liên quan trên các trang chấm { #related-problems-in-online-judges }

Danh sách các bài có thể giải bằng thuật toán Bellman-Ford:

* [E-OLYMP #1453 "Ford-Bellman" [difficulty: low]](https://www.e-olymp.com/en/problems/1453)
* [UVA #423 "MPI Maelstrom" [difficulty: low]](http://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=364)
* [UVA #534 "Frogger" [difficulty: medium]](http://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=7&page=show_problem&problem=475)
* [UVA #10099 "The Tourist Guide" [difficulty: medium]](http://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=12&page=show_problem&problem=1040)
* [UVA #515 "King" [difficulty: medium]](http://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=456)
* [UVA 12519 - The Farnsworth Parabox](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=3964)

Xem thêm danh sách bài trong bài viết [Tìm chu trình âm trong đồ thị](finding-negative-cycle-in-graph.md).
* [CSES - High Score](https://cses.fi/problemset/task/1673)
* [CSES - Cycle Finding](https://cses.fi/problemset/task/1197)
