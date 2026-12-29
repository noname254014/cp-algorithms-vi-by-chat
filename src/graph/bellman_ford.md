---
tags:
  - Translated
e_maxx_link: ford_bellman
---

# Thuật toán Bellman-Ford { #bellman-ford-algorithm }

**Đường đi ngắn nhất một nguồn với các cạnh có trọng số âm**

Giả sử ta được cho một đồ thị có hướng có trọng số $G$ với $n$ đỉnh và $m$ cạnh, và một đỉnh $v$ được chỉ định. Ta muốn tìm độ dài các đường đi ngắn nhất từ đỉnh $v$ đến mọi đỉnh khác.

Khác với thuật toán Dijkstra, thuật toán này cũng có thể được áp dụng cho các đồ thị chứa các cạnh có trọng số âm. Tuy nhiên, nếu đồ thị chứa một chu trình có trọng số âm, thì rõ ràng, đường đi ngắn nhất đến một số đỉnh có thể không tồn tại (do thực tế độ dài của đường đi ngắn nhất phải bằng trừ vô cực); tuy nhiên, thuật toán này có thể được sửa đổi để báo hiệu sự tồn tại của một chu trình có trọng số âm, hoặc thậm chí suy ra chu trình này.

Thuật toán mang tên của hai nhà khoa học người Mỹ: Richard Bellman và Lester Ford. Thực tế Ford đã phát minh ra thuật toán này năm 1956 trong quá trình nghiên cứu một bài toán toán học khác, cuối cùng quy về một bài toán con là tìm các đường đi ngắn nhất trong đồ thị, và Ford đã phác thảo thuật toán để giải bài toán này. Năm 1958, Bellman đã xuất bản một bài báo chuyên về bài toán tìm đường đi ngắn nhất, và trong bài báo đó ông đã phát biểu rõ ràng thuật toán dưới dạng mà chúng ta biết đến ngày nay.

## Mô tả thuật toán { #description-of-the-algorithm }

Hãy giả sử rằng đồ thị không chứa chu trình có trọng số âm. Trường hợp có chu trình có trọng số âm sẽ được thảo luận bên dưới trong một phần riêng.

Ta sẽ tạo một mảng các khoảng cách $d[0 \ldots n-1]$, mảng này sau khi thuật toán chạy xong sẽ chứa đáp án của bài toán. Ban đầu ta điền nó như sau: $d[v] = 0$, và tất cả các phần tử $d[ ]$ khác bằng vô cực $\infty$.

Thuật toán gồm nhiều pha. Mỗi pha quét qua tất cả các cạnh của đồ thị, và thuật toán cố thực hiện **nới lỏng** (relaxation) dọc theo mỗi cạnh $(a,b)$ có trọng số $c$. Nới lỏng dọc theo các cạnh là một nỗ lực cải thiện giá trị $d[b]$ sử dụng giá trị $d[a] + c$. Thực tế, nó có nghĩa là ta đang cố cải thiện đáp án cho đỉnh này sử dụng cạnh $(a,b)$ và đáp án hiện tại cho đỉnh $a$.

Người ta khẳng định rằng $n-1$ pha của thuật toán là đủ để tính đúng độ dài của tất cả các đường đi ngắn nhất trong đồ thị (một lần nữa, ta tin rằng các chu trình có trọng số âm không tồn tại). Với các đỉnh không với tới được, khoảng cách $d[ ]$ sẽ vẫn bằng vô cực $\infty$.

## Cài đặt { #implementation }

Khác với nhiều thuật toán đồ thị khác, đối với thuật toán Bellman-Ford, thuận tiện hơn khi biểu diễn đồ thị bằng một danh sách duy nhất chứa tất cả các cạnh (thay vì $n$ danh sách cạnh — các cạnh từ mỗi đỉnh). Ta bắt đầu cài đặt với một cấu trúc $\rm edge$ để biểu diễn các cạnh. Đầu vào của thuật toán là các số $n$, $m$, danh sách $e$ các cạnh và đỉnh bắt đầu $v$. Tất cả các đỉnh được đánh số từ $0$ đến $n - 1$.

### Cài đặt đơn giản nhất { #the-simplest-implementation }

Hằng số $\rm INF$ biểu thị số "vô cực" — nó nên được chọn sao cho nó lớn hơn tất cả các độ dài đường đi có thể.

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

Phép kiểm tra `if (d[e.a] < INF)` chỉ cần thiết nếu đồ thị chứa các cạnh có trọng số âm: việc không có kiểm tra này sẽ dẫn đến nới lỏng từ các đỉnh mà đến chúng chưa tìm được đường đi, và khoảng cách sai, kiểu $\infty - 1$, $\infty - 2$ v.v. sẽ xuất hiện.

### Cài đặt tốt hơn { #a-better-implementation }

Thuật toán này có thể được tăng tốc đôi chút: thường ta đã có đáp án sau vài pha và không có công việc hữu ích nào được thực hiện trong các pha còn lại, chỉ là lãng phí việc thăm tất cả các cạnh. Vậy, hãy giữ một cờ, để cho biết có gì đó thay đổi trong pha hiện tại hay không, và nếu một pha nào đó không có gì thay đổi, thuật toán có thể dừng lại. (Tối ưu này không cải thiện hành vi tiệm cận, tức là một số đồ thị vẫn sẽ cần tất cả $n-1$ pha, nhưng tăng tốc đáng kể hành vi của thuật toán "trung bình", tức là trên các đồ thị ngẫu nhiên.)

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

### Khôi phục đường đi { #retrieving-path }

Bây giờ hãy xem cách sửa đổi thuật toán để nó không chỉ tìm độ dài của các đường đi ngắn nhất, mà còn cho phép khôi phục các đường đi ngắn nhất.

Để làm điều đó, hãy tạo một mảng khác $p[0 \ldots n-1]$, trong đó với mỗi đỉnh ta lưu "tiền nhiệm" của nó, tức là đỉnh áp chót trong đường đi ngắn nhất dẫn đến nó. Thực tế, đường đi ngắn nhất đến bất kỳ đỉnh $a$ nào là một đường đi ngắn nhất đến một đỉnh $p[a]$ nào đó, mà ta thêm $a$ vào cuối đường đi.

Lưu ý rằng thuật toán hoạt động theo cùng logic: nó giả định rằng khoảng cách ngắn nhất đến một đỉnh đã được tính, và cố cải thiện khoảng cách ngắn nhất đến các đỉnh khác từ đỉnh đó. Do đó, tại thời điểm cải thiện ta chỉ cần ghi nhớ $p[ ]$, tức là đỉnh mà từ đó sự cải thiện này đã xảy ra.

Sau đây là cài đặt Bellman-Ford với việc khôi phục đường đi ngắn nhất đến một nút $t$ cho trước:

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

Ở đây, bắt đầu từ đỉnh $t$, ta đi qua các tiền nhiệm cho đến khi đạt đỉnh bắt đầu không có tiền nhiệm, và lưu tất cả các đỉnh trên đường đi vào danh sách $\rm path$. Danh sách này là một đường đi ngắn nhất từ $v$ đến $t$, nhưng theo thứ tự ngược lại, nên ta gọi hàm $\rm reverse()$ trên $\rm path$ rồi xuất đường đi.

## Chứng minh thuật toán { #the-proof-of-the-algorithm }

Trước tiên, lưu ý rằng với tất cả các đỉnh không với tới được $u$, thuật toán sẽ hoạt động đúng, nhãn $d[u]$ sẽ vẫn bằng vô cực (vì thuật toán Bellman-Ford sẽ tìm được một cách nào đó đến tất cả các đỉnh với tới được từ đỉnh bắt đầu $v$, và nới lỏng cho tất cả các đỉnh còn lại sẽ không bao giờ xảy ra).

Bây giờ hãy chứng minh khẳng định sau: Sau khi pha thứ $i_{th}$ thực hiện, thuật toán Bellman-Ford tìm đúng tất cả các đường đi ngắn nhất có số cạnh không vượt quá $i$.

Nói cách khác, với bất kỳ đỉnh $a$ nào, hãy ký hiệu $k$ là số cạnh trong đường đi ngắn nhất đến nó (nếu có nhiều đường đi như vậy, ta có thể lấy bất kỳ đường nào). Theo phát biểu này, thuật toán đảm bảo rằng sau pha thứ $k_{th}$, đường đi ngắn nhất cho đỉnh $a$ sẽ được tìm thấy.

**Chứng minh**:
Xét một đỉnh $a$ bất kỳ mà từ đỉnh bắt đầu $v$ có đường đi đến nó, và xét một đường đi ngắn nhất đến nó $(p_0=v, p_1, \ldots, p_k=a)$. Trước pha đầu tiên, đường đi ngắn nhất đến đỉnh $p_0 = v$ đã được tìm đúng. Trong pha đầu tiên, cạnh $(p_0,p_1)$ đã được thuật toán kiểm tra, và do đó, khoảng cách đến đỉnh $p_1$ đã được tính đúng sau pha đầu tiên. Lặp lại phát biểu này $k$ lần, ta thấy rằng sau pha thứ $k_{th}$, khoảng cách đến đỉnh $p_k = a$ được tính đúng, điều mà ta muốn chứng minh.

Điều cuối cùng cần lưu ý là bất kỳ đường đi ngắn nhất nào cũng không thể có nhiều hơn $n - 1$ cạnh. Do đó, thuật toán chạy đủ đến pha thứ $(n-1)_{th}$. Sau đó, được đảm bảo rằng không phép nới lỏng nào sẽ cải thiện được khoảng cách đến một đỉnh nào đó.

## Trường hợp có chu trình âm { #the-case-of-a-negative-cycle }

Ở mọi nơi trên, ta đã xét rằng không có chu trình âm trong đồ thị (chính xác hơn, ta quan tâm đến một chu trình âm với tới được từ đỉnh bắt đầu $v$, và đối với các chu trình không với tới được thì không có gì thay đổi trong thuật toán trên). Khi có một (hoặc nhiều) chu trình âm, có thêm các biến phức tạp liên quan đến thực tế rằng khoảng cách đến tất cả các đỉnh trong chu trình này, cũng như khoảng cách đến các đỉnh với tới được từ chu trình này là không xác định — chúng phải bằng trừ vô cực $(- \infty)$.

Dễ thấy rằng thuật toán Bellman-Ford có thể nới lỏng vô tận giữa tất cả các đỉnh của chu trình này và các đỉnh với tới được từ nó. Do đó, nếu ta không giới hạn số pha ở $n - 1$, thuật toán sẽ chạy vô hạn, liên tục cải thiện khoảng cách từ các đỉnh này.

Từ đó ta thu được **tiêu chí cho sự tồn tại của chu trình có trọng số âm với tới được từ đỉnh nguồn $v$**: sau pha thứ $(n-1)_{th}$, nếu ta chạy thuật toán thêm một pha nữa, và nó thực hiện ít nhất một phép nới lỏng nữa, thì đồ thị chứa một chu trình có trọng số âm với tới được từ $v$; ngược lại, chu trình như vậy không tồn tại.

Hơn nữa, nếu tìm thấy chu trình như vậy, thuật toán Bellman-Ford có thể được sửa đổi sao cho nó khôi phục được chu trình này dưới dạng một chuỗi các đỉnh chứa trong nó. Để làm điều này, chỉ cần ghi nhớ đỉnh cuối cùng $x$ mà tại đó có phép nới lỏng trong pha thứ $n_{th}$. Đỉnh này hoặc nằm trên một chu trình có trọng số âm, hoặc với tới được từ nó. Để lấy các đỉnh được đảm bảo nằm trên chu trình âm, bắt đầu từ đỉnh $x$, đi qua các tiền nhiệm $n$ lần. Theo cách này, ta sẽ đến đỉnh $y$, đỉnh được đảm bảo nằm trên chu trình âm. Ta phải đi từ đỉnh này, qua các tiền nhiệm, cho đến khi quay lại chính đỉnh $y$ (và điều này sẽ xảy ra, vì nới lỏng trong một chu trình có trọng số âm xảy ra theo dạng vòng tròn).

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

Do sự tồn tại của chu trình âm, trong $n$ lần lặp của thuật toán, các khoảng cách có thể đi xa vào miền âm (đến các số âm có độ lớn cỡ $-n m W$, trong đó $W$ là giá trị tuyệt đối lớn nhất của bất kỳ trọng số nào trong đồ thị). Do đó trong mã, ta áp dụng thêm các biện pháp chống tràn số nguyên như sau:

```cpp
d[e.b] = max(-INF, d[e.a] + e.cost);
```

Cài đặt trên tìm một chu trình âm với tới được từ một đỉnh bắt đầu $v$ nào đó; tuy nhiên, thuật toán có thể được sửa đổi để chỉ tìm bất kỳ chu trình âm nào trong đồ thị. Để làm điều này, ta cần đặt tất cả các khoảng cách $d[i]$ bằng không thay vì vô cực — như thể ta đang tìm đường đi ngắn nhất từ tất cả các đỉnh đồng thời; tính đúng đắn của việc phát hiện chu trình âm không bị ảnh hưởng.

Thêm về chủ đề này — xem bài viết riêng, [Tìm chu trình âm trong đồ thị](finding-negative-cycle-in-graph.md).

## Thuật toán Đường đi Ngắn nhất Nhanh hơn (SPFA) { #shortest-path-faster-algorithm-spfa }

SPFA là một cải tiến của thuật toán Bellman-Ford tận dụng thực tế rằng không phải tất cả các lần thử nới lỏng đều thành công.
Ý tưởng chính là tạo một hàng đợi chỉ chứa các đỉnh đã được nới lỏng nhưng vẫn có thể nới lỏng tiếp các hàng xóm của chúng.
Và mỗi khi ta có thể nới lỏng một hàng xóm nào đó, ta nên đưa nó vào hàng đợi. Thuật toán này cũng có thể được dùng để phát hiện chu trình âm như Bellman-Ford.

Trường hợp xấu nhất của thuật toán này bằng $O(n m)$ của Bellman-Ford, nhưng trong thực tế nó chạy nhanh hơn nhiều và [một số người khẳng định nó thậm chí chạy trong $O(m)$ trung bình](https://en.wikipedia.org/wiki/Shortest_Path_Faster_Algorithm#Average-case_performance). Tuy nhiên hãy cẩn thận, vì thuật toán này là tất định và rất dễ tạo các phản ví dụ khiến thuật toán chạy trong $O(n m)$.

Có một số điều cần lưu ý trong cài đặt, chẳng hạn thực tế rằng thuật toán chạy mãi nếu có chu trình âm.
Để tránh điều này, có thể tạo một bộ đếm lưu số lần một đỉnh đã được nới lỏng và dừng thuật toán ngay khi một đỉnh nào đó được nới lỏng lần thứ $n$.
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


## Các bài toán liên quan trên các trang chấm bài { #related-problems-in-online-judges }

Danh sách các bài có thể được giải bằng thuật toán Bellman-Ford:

* [E-OLYMP #1453 "Ford-Bellman" [difficulty: low]](https://www.e-olymp.com/en/problems/1453)
* [UVA #423 "MPI Maelstrom" [difficulty: low]](http://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=364)
* [UVA #534 "Frogger" [difficulty: medium]](http://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=7&page=show_problem&problem=475)
* [UVA #10099 "The Tourist Guide" [difficulty: medium]](http://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=12&page=show_problem&problem=1040)
* [UVA #515 "King" [difficulty: medium]](http://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=456)
* [UVA 12519 - The Farnsworth Parabox](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=3964)

Xem thêm danh sách bài toán trong bài viết [Tìm chu trình âm trong đồ thị](finding-negative-cycle-in-graph.md).
* [CSES - High Score](https://cses.fi/problemset/task/1673)
* [CSES - Cycle Finding](https://cses.fi/problemset/task/1197)
