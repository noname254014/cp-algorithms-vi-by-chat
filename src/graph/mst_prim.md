---
tags:
  - Translated
e_maxx_link: mst_prim
---

# Cây khung nhỏ nhất - Thuật toán Prim { #minimum-spanning-tree-prims-algorithm }

Cho một đồ thị vô hướng có trọng số $G$ với $n$ đỉnh và $m$ cạnh.
Bạn muốn tìm một cây khung của đồ thị này nối tất cả các đỉnh và có trọng số nhỏ nhất (tức là tổng trọng số của các cạnh là tối thiểu).
Một cây khung là một tập các cạnh sao cho bất kỳ đỉnh nào cũng có thể đến bất kỳ đỉnh khác qua đúng một đường đi đơn.
Cây khung có trọng số nhỏ nhất được gọi là cây khung nhỏ nhất.

Trong hình bên trái bạn có thể thấy một đồ thị vô hướng có trọng số, và trong hình bên phải bạn có thể thấy cây khung nhỏ nhất tương ứng.

<div style="text-align: center;">
  <img src="MST_before.png" alt="Đồ thị ngẫu nhiên">
  <img src="MST_after.png" alt="MST của đồ thị này">
</div>

Dễ thấy rằng bất kỳ cây khung nào cũng nhất thiết phải chứa $n-1$ cạnh.

Bài toán này xuất hiện khá tự nhiên trong rất nhiều bài toán.
Ví dụ trong bài toán sau:
có $n$ thành phố và với mỗi cặp thành phố ta được cho chi phí để xây một con đường giữa chúng (hoặc ta biết rằng về mặt vật lý không thể xây đường giữa chúng).
Ta phải xây các con đường, sao cho ta có thể đi từ mỗi thành phố đến mọi thành phố khác, và chi phí xây tất cả các con đường là tối thiểu.

## Thuật toán Prim { #prims-algorithm }

Thuật toán này ban đầu được phát hiện bởi nhà toán học người Séc Vojtěch Jarník vào năm 1930.
Tuy nhiên thuật toán này được biết đến nhiều hơn dưới tên thuật toán Prim theo nhà toán học người Mỹ Robert Clay Prim, người đã phát hiện lại và công bố lại nó vào năm 1957.
Ngoài ra Edsger Dijkstra cũng công bố thuật toán này vào năm 1959.

### Mô tả thuật toán { #algorithm-description }

Ở đây ta mô tả thuật toán ở dạng đơn giản nhất.
Cây khung nhỏ nhất được xây dần bằng cách thêm các cạnh từng cái một.
Ban đầu cây khung chỉ gồm một đỉnh duy nhất (được chọn tùy ý).
Sau đó cạnh có trọng số nhỏ nhất đi ra từ đỉnh này được chọn và thêm vào cây khung.
Sau đó cây khung đã gồm hai đỉnh.
Bây giờ chọn và thêm cạnh có trọng số nhỏ nhất có một đầu ở một đỉnh đã được chọn (tức là một đỉnh đã là một phần của cây khung), và đầu kia ở một đỉnh chưa được chọn.
Và cứ thế, tức là mỗi lần ta chọn và thêm cạnh có trọng số tối thiểu nối một đỉnh đã chọn với một đỉnh chưa chọn.
Quá trình được lặp lại cho đến khi cây khung chứa tất cả các đỉnh (hoặc tương đương cho đến khi ta có $n - 1$ cạnh).

Cuối cùng cây khung được xây sẽ là tối thiểu.
Nếu đồ thị ban đầu không liên thông, thì không tồn tại cây khung, nên số cạnh được chọn sẽ ít hơn $n - 1$.

### Chứng minh { #proof }

Gọi đồ thị $G$ là liên thông, tức là đáp án tồn tại.
Ta ký hiệu bằng $T$ đồ thị kết quả tìm được bởi thuật toán Prim, và bằng $S$ cây khung nhỏ nhất.
Hiển nhiên $T$ thực sự là một cây khung và là đồ thị con của $G$.
Ta chỉ cần chứng minh rằng trọng số của $S$ và $T$ trùng nhau.

Xét lần đầu tiên trong thuật toán khi ta thêm một cạnh vào $T$ mà không phải là một phần của $S$.
Hãy ký hiệu cạnh này là $e$, các đầu của nó là $a$ và $b$, và tập các đỉnh đã được chọn là $V$ ($a \in V$ và $b \notin V$, hoặc ngược lại).

Trong cây khung nhỏ nhất $S$, các đỉnh $a$ và $b$ được nối bởi một đường đi nào đó $P$.
Trên đường đi này ta có thể tìm một cạnh $f$ sao cho một đầu của $f$ nằm trong $V$ và đầu kia thì không.
Vì thuật toán đã chọn $e$ thay vì $f$, điều đó có nghĩa là trọng số của $f$ lớn hơn hoặc bằng trọng số của $e$.

Ta thêm cạnh $e$ vào cây khung nhỏ nhất $S$ và xóa cạnh $f$.
Bằng cách thêm $e$ ta đã tạo ra một chu trình, và vì $f$ cũng là một phần của chu trình duy nhất đó, bằng cách xóa nó đồ thị kết quả lại không có chu trình.
Và vì ta chỉ xóa một cạnh khỏi chu trình, đồ thị kết quả vẫn liên thông.

Cây khung kết quả không thể có tổng trọng số lớn hơn, vì trọng số của $e$ không lớn hơn trọng số của $f$, và nó cũng không thể có trọng số nhỏ hơn vì $S$ là một cây khung nhỏ nhất.
Điều này có nghĩa là bằng cách thay thế cạnh $f$ bằng $e$ ta đã tạo ra một cây khung nhỏ nhất khác.
Và $e$ phải có trọng số bằng $f$.

Vậy tất cả các cạnh ta chọn trong thuật toán Prim đều có cùng trọng số như các cạnh của bất kỳ cây khung nhỏ nhất nào, điều này có nghĩa là thuật toán Prim thực sự tạo ra một cây khung nhỏ nhất.

## Cài đặt { #implementation }

Độ phức tạp của thuật toán phụ thuộc vào cách ta tìm cạnh tối thiểu tiếp theo trong số các cạnh thích hợp.
Có nhiều cách tiếp cận khác nhau dẫn đến các độ phức tạp khác nhau và các cài đặt khác nhau.

### Các cài đặt tầm thường: $O(n m)$ và $O(n^2 + m \log n)$ { #trivial-implementations-on-m-and-on2-m-log-n }

Nếu ta tìm cạnh bằng cách lặp qua tất cả các cạnh có thể, thì mất $O(m)$ thời gian để tìm cạnh có trọng số tối thiểu.
Độ phức tạp tổng sẽ là $O(n m)$.
Trong trường hợp xấu nhất điều này là $O(n^3)$, rất chậm.

Thuật toán này có thể được cải tiến nếu ta chỉ xem xét một cạnh từ mỗi đỉnh đã được chọn.
Ví dụ ta có thể sắp xếp các cạnh từ mỗi đỉnh theo thứ tự tăng dần của trọng số của chúng, và lưu một con trỏ đến cạnh hợp lệ đầu tiên (tức là một cạnh đi đến một đỉnh chưa được chọn).
Sau đó sau khi tìm và chọn cạnh tối thiểu, ta cập nhật các con trỏ.
Điều này cho độ phức tạp $O(n^2 + m)$, và để sắp xếp các cạnh thêm $O(m \log n)$, cho độ phức tạp $O(n^2 \log n)$ trong trường hợp xấu nhất.

Dưới đây ta xét hai thuật toán hơi khác nhau, một cho đồ thị dày và một cho đồ thị thưa, cả hai đều có độ phức tạp tốt hơn.

### Đồ thị dày: $O(n^2)$ { #dense-graphs-on2 }

Ta tiếp cận bài toán này từ một góc độ khác:
với mỗi đỉnh chưa được chọn ta sẽ lưu cạnh tối thiểu đến một đỉnh đã được chọn.

Sau đó trong một bước ta chỉ cần xem xét các cạnh trọng số tối thiểu này, điều này sẽ có độ phức tạp $O(n)$.

Sau khi thêm một cạnh một số con trỏ cạnh tối thiểu phải được tính lại.
Lưu ý rằng các trọng số chỉ có thể giảm, tức là cạnh có trọng số tối thiểu của mỗi đỉnh chưa được chọn có thể vẫn giữ nguyên, hoặc nó sẽ được cập nhật bởi một cạnh đến đỉnh mới được chọn.
Do đó giai đoạn này cũng có thể được thực hiện trong $O(n)$.

Vậy ta thu được một phiên bản của thuật toán Prim với độ phức tạp $O(n^2)$.

Đặc biệt cài đặt này rất tiện lợi cho bài toán Cây khung Nhỏ nhất Euclid:
ta có $n$ điểm trên mặt phẳng và khoảng cách giữa mỗi cặp điểm là khoảng cách Euclid giữa chúng, và ta muốn tìm cây khung nhỏ nhất cho đồ thị đầy đủ này.
Bài toán này có thể được giải bởi thuật toán đã mô tả trong $O(n^2)$ thời gian và $O(n)$ bộ nhớ, điều không thể thực hiện với [thuật toán Kruskal](mst_kruskal.md).

```cpp
int n;
vector<vector<int>> adj; // ma trận kề của đồ thị
const int INF = 1000000000; // trọng số INF nghĩa là không có cạnh

struct Edge {
    int w = INF, to = -1;
};

void prim() {
    int total_weight = 0;
    vector<bool> selected(n, false);
    vector<Edge> min_e(n);
    min_e[0].w = 0;

    for (int i=0; i<n; ++i) {
        int v = -1;
        for (int j = 0; j < n; ++j) {
            if (!selected[j] && (v == -1 || min_e[j].w < min_e[v].w))
                v = j;
        }

        if (min_e[v].w == INF) {
            cout << "No MST!" << endl;
            exit(0);
        }

        selected[v] = true;
        total_weight += min_e[v].w;
        if (min_e[v].to != -1)
            cout << v << " " << min_e[v].to << endl;

        for (int to = 0; to < n; ++to) {
            if (adj[v][to] < min_e[to].w)
                min_e[to] = {adj[v][to], v};
        }
    }

    cout << total_weight << endl;
}
```

Ma trận kề `adj[][]` có kích thước $n \times n$ lưu các trọng số của các cạnh, và nó dùng trọng số `INF` nếu không tồn tại cạnh giữa hai đỉnh.
Thuật toán dùng hai mảng: cờ `selected[]` cho biết đỉnh nào ta đã chọn, và mảng `min_e[]` lưu cạnh có trọng số tối thiểu đến một đỉnh đã chọn cho mỗi đỉnh chưa được chọn (nó lưu trọng số và đỉnh đầu kia).
Thuật toán thực hiện $n$ bước, ở mỗi vòng lặp đỉnh có trọng số cạnh nhỏ nhất được chọn, và `min_e[]` của tất cả các đỉnh khác được cập nhật.

### Đồ thị thưa: $O(m \log n)$ { #sparse-graphs-om-log-n }

Trong thuật toán đã mô tả ở trên, có thể diễn giải các phép toán tìm giá trị nhỏ nhất và sửa đổi một số giá trị như các phép toán tập hợp.
Hai phép toán cổ điển này được hỗ trợ bởi nhiều cấu trúc dữ liệu, ví dụ bởi `set` trong C++ (được cài đặt qua cây đỏ-đen).

Thuật toán chính vẫn giữ nguyên, nhưng bây giờ ta có thể tìm cạnh tối thiểu trong $O(\log n)$ thời gian.
Mặt khác, việc tính lại các con trỏ bây giờ sẽ mất $O(n \log n)$ thời gian, tệ hơn so với thuật toán trước.

Nhưng khi ta xét rằng ta chỉ cần cập nhật $O(m)$ lần tổng cộng, và thực hiện $O(n)$ lần tìm cạnh tối thiểu, thì độ phức tạp tổng sẽ là $O(m \log n)$.
Đối với đồ thị thưa điều này tốt hơn thuật toán trên, nhưng đối với đồ thị dày nó sẽ chậm hơn.

```cpp
const int INF = 1000000000;

struct Edge {
    int w = INF, to = -1;
    bool operator<(Edge const& other) const {
        return make_pair(w, to) < make_pair(other.w, other.to);
    }
};

int n;
vector<vector<Edge>> adj;

void prim() {
    int total_weight = 0;
    vector<Edge> min_e(n);
    min_e[0].w = 0;
    set<Edge> q;
    q.insert({0, 0});
    vector<bool> selected(n, false);
    for (int i = 0; i < n; ++i) {
        if (q.empty()) {
            cout << "No MST!" << endl;
            exit(0);
        }

        int v = q.begin()->to;
        selected[v] = true;
        total_weight += q.begin()->w;
        q.erase(q.begin());

        if (min_e[v].to != -1)
            cout << v << " " << min_e[v].to << endl;

        for (Edge e : adj[v]) {
            if (!selected[e.to] && e.w < min_e[e.to].w) {
                q.erase({min_e[e.to].w, e.to});
                min_e[e.to] = {e.w, v};
                q.insert({e.w, e.to});
            }
        }
    }

    cout << total_weight << endl;
}
```

Ở đây đồ thị được biểu diễn qua danh sách kề `adj[]`, trong đó `adj[v]` chứa tất cả các cạnh (dưới dạng cặp trọng số và đích) cho đỉnh `v`.
`min_e[v]` sẽ lưu trọng số của cạnh nhỏ nhất từ đỉnh `v` đến một đỉnh đã được chọn (lại dưới dạng cặp trọng số và đích).
Ngoài ra hàng đợi `q` được điền với tất cả các đỉnh chưa được chọn theo thứ tự tăng dần của trọng số `min_e`.
Thuật toán thực hiện `n` bước, ở mỗi bước nó chọn đỉnh `v` có trọng số `min_e` nhỏ nhất (bằng cách trích nó ra từ đầu hàng đợi), sau đó xem xét tất cả các cạnh từ đỉnh này và cập nhật các giá trị trong `min_e` (trong quá trình cập nhật ta cũng cần xóa cạnh cũ khỏi hàng đợi `q` và chèn cạnh mới vào).
