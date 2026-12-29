---
tags:
  - Translated
e_maxx_link: bridge_searching_online
---

# Tìm cầu trực tuyến (online) { #finding-bridges-online }

Cho một đồ thị vô hướng.
Cầu là một cạnh mà khi bị xóa sẽ làm đồ thị mất liên thông (hay chính xác hơn, làm tăng số thành phần liên thông).
Nhiệm vụ của ta là tìm tất cả các cầu trong đồ thị đã cho.

Nói không chính thức, bài toán này có thể phát biểu như sau:
ta phải tìm tất cả các con đường “quan trọng” trên bản đồ giao thông đã cho, tức là những con đường mà khi xóa bất kỳ con nào trong số đó sẽ khiến một số thành phố không còn đường đi đến các thành phố khác.

Đã có bài [Tìm cầu trong $O(N+M)$](bridge-searching.md) giải bài toán này bằng cách duyệt [tìm kiếm theo chiều sâu](depth-first-search.md).
Thuật toán đó sẽ phức tạp hơn nhiều, nhưng nó có một ưu điểm lớn:
thuật toán được mô tả trong bài này hoạt động trực tuyến (online), nghĩa là đồ thị đầu vào không cần phải biết trước.
Các cạnh được thêm vào từng cạnh một, và sau mỗi lần thêm, thuật toán đếm lại tất cả các cầu trong đồ thị hiện tại.
Nói cách khác, thuật toán được thiết kế để hoạt động hiệu quả trên một đồ thị động, thay đổi liên tục.

Phát biểu chặt chẽ hơn của bài toán như sau:
Ban đầu đồ thị rỗng và gồm $n$ đỉnh.
Sau đó ta nhận được các cặp đỉnh $(a, b)$, mỗi cặp biểu diễn một cạnh được thêm vào đồ thị.
Sau mỗi cạnh nhận được, tức là sau khi thêm mỗi cạnh, hãy in ra số cầu hiện tại trong đồ thị.

Cũng có thể duy trì một danh sách tất cả các cầu, đồng thời hỗ trợ tường minh các thành phần liên thông 2-cạnh (2-edge-connected component).

Thuật toán mô tả dưới đây chạy trong thời gian $O(n \log n + m)$, trong đó $m$ là số cạnh.
Thuật toán dựa trên cấu trúc dữ liệu [Disjoint Set Union](../data_structures/disjoint_set_union.md) (DSU).
Tuy nhiên cài đặt trong bài này chạy trong thời gian $O(n \log n + m \log n)$, vì nó dùng phiên bản DSU đơn giản hóa, không có tối ưu Union by Rank (hợp theo hạng).

## Thuật toán { #algorithm }

Trước tiên hãy định nghĩa thành phần liên thông $k$-cạnh:
đó là một thành phần liên thông vẫn giữ liên thông khi ta xóa đi ít hơn $k$ cạnh bất kỳ.

Rất dễ thấy rằng các cầu chia đồ thị thành các thành phần liên thông 2-cạnh.
Nếu ta nén mỗi thành phần liên thông 2-cạnh đó thành một đỉnh và chỉ giữ lại các cầu làm cạnh trong đồ thị đã nén, ta thu được một đồ thị không có chu trình, tức là một rừng.

Thuật toán mô tả dưới đây duy trì tường minh rừng này cũng như các thành phần liên thông 2-cạnh.

Rõ ràng lúc đầu, khi đồ thị rỗng, nó chứa $n$ thành phần liên thông 2-cạnh, mà bản thân chúng không hề liên thông với nhau.

Khi thêm cạnh tiếp theo $(a, b)$ có thể xảy ra ba tình huống:

*   Cả hai đỉnh $a$ và $b$ nằm trong cùng một thành phần liên thông 2-cạnh - khi đó cạnh này không phải là cầu, và không thay đổi gì trong cấu trúc rừng, nên ta có thể bỏ qua cạnh này.

    Như vậy, trong trường hợp này số cầu không đổi.

*   Các đỉnh $a$ và $b$ nằm trong hai thành phần liên thông hoàn toàn khác nhau, tức là mỗi đỉnh thuộc một cây khác nhau.
    Trong trường hợp này, cạnh $(a, b)$ trở thành một cầu mới, và hai cây này được hợp thành một (và tất cả các cầu cũ vẫn còn).

    Như vậy, trong trường hợp này số cầu tăng thêm một.

*   Các đỉnh $a$ và $b$ nằm trong cùng một thành phần liên thông, nhưng ở hai thành phần liên thông 2-cạnh khác nhau.
    Trong trường hợp này, cạnh này cùng với một số cầu cũ tạo thành một chu trình.
    Tất cả các cầu đó ngừng là cầu, và chu trình thu được phải được nén thành một thành phần liên thông 2-cạnh mới.

    <!-- vi:them -->
    > **Ghi chú của người dịch:** Bản gốc viết "All these bridges end being bridges", có vẻ là lỗi chính tả. Theo ngữ cảnh (số cầu giảm đi) thì các cầu trên chu trình ngừng là cầu.
    <!-- /vi:them -->

    Như vậy, trong trường hợp này số cầu giảm đi một hoặc nhiều hơn.

Do đó toàn bộ bài toán được quy về việc cài đặt hiệu quả tất cả các thao tác này trên rừng các thành phần liên thông 2-cạnh.

## Cấu trúc dữ liệu để lưu rừng { #data-structures-for-storing-the-forest }

Cấu trúc dữ liệu duy nhất ta cần là [Disjoint Set Union](../data_structures/disjoint_set_union.md).
Thực ra ta sẽ tạo hai bản sao của cấu trúc này:
một bản để duy trì các thành phần liên thông, bản kia để duy trì các thành phần liên thông 2-cạnh.
Ngoài ra ta lưu cấu trúc của các cây trong rừng các thành phần liên thông 2-cạnh bằng con trỏ:
Mỗi thành phần liên thông 2-cạnh sẽ lưu chỉ số `par[]` của tổ tiên của nó trong cây.

Bây giờ ta sẽ lần lượt phân tích từng thao tác mà ta cần học cách cài đặt:

  * Kiểm tra hai đỉnh có nằm trong cùng một thành phần liên thông / thành phần liên thông 2-cạnh hay không.
    Việc này được thực hiện bằng thuật toán DSU thông thường, ta chỉ cần tìm và so sánh các phần tử đại diện của hai DSU.
  
  * Nối hai cây khi có một cạnh $(a, b)$.
    Vì có thể xảy ra trường hợp cả đỉnh $a$ lẫn đỉnh $b$ đều không phải là gốc của cây của chúng, cách duy nhất để nối hai cây này là đổi gốc một trong số chúng.
    Ví dụ, ta có thể đổi gốc cây chứa đỉnh $a$, rồi gắn nó vào cây kia bằng cách đặt tổ tiên của $a$ thành $b$.
  
    Tuy nhiên câu hỏi về hiệu quả của thao tác đổi gốc nảy sinh:
    để đổi gốc cây có gốc $r$ sang đỉnh $v$, ta phải đi qua tất cả các đỉnh trên đường đi giữa $v$ và $r$, đảo ngược hướng các con trỏ `par[]`, đồng thời thay đổi các tham chiếu đến tổ tiên trong DSU phụ trách các thành phần liên thông.
  
    Như vậy, chi phí đổi gốc là $O(h)$, trong đó $h$ là chiều cao của cây.
    Ta có thể đưa ra ước lượng còn tệ hơn là chi phí là $O(\text{size})$, với $\text{size}$ là số đỉnh trong cây.
    Độ phức tạp cuối cùng sẽ không khác.
  
    Bây giờ ta áp dụng một kỹ thuật chuẩn: ta đổi gốc cây chứa ít đỉnh hơn.
    Khi đó trực giác cho thấy trường hợp xấu nhất là khi hai cây có kích thước gần bằng nhau được hợp lại, nhưng kết quả là một cây có kích thước gấp đôi.
    Điều này không cho phép tình huống đó xảy ra nhiều lần.
  
    Nói chung, tổng chi phí có thể viết dưới dạng một hệ thức truy hồi:
    
    \[ T(n) = \max_{k = 1 \ldots n-1} \left\{ T(k) + T(n - k) + O(\min(k, n - k))\right\} \]
    
    $T(n)$ là số thao tác cần thiết để tạo ra một cây có $n$ đỉnh bằng cách đổi gốc và hợp nhất các cây.
    Một cây kích thước $n$ có thể được tạo ra bằng cách hợp hai cây nhỏ hơn có kích thước $k$ và $n - k$.
    Hệ thức truy hồi này có nghiệm $T(n) = O (n \log n)$.
  
    Như vậy, tổng thời gian dành cho tất cả các thao tác đổi gốc sẽ là $O(n \log n)$ nếu ta luôn đổi gốc cây nhỏ hơn trong hai cây.
  
    Ta sẽ phải duy trì kích thước của mỗi thành phần liên thông, nhưng cấu trúc dữ liệu DSU cho phép điều này một cách dễ dàng.
  
  * Tìm chu trình được tạo ra khi thêm một cạnh mới $(a, b)$.
    Vì $a$ và $b$ đã liên thông trong cây, ta cần tìm [tổ tiên chung gần nhất](lca.md) (Lowest Common Ancestor, LCA) của hai đỉnh $a$ và $b$.
    Chu trình sẽ gồm các đường đi từ $b$ đến LCA, từ LCA đến $a$, và cạnh từ $a$ đến $b$.
  
    Sau khi tìm được chu trình, ta nén tất cả các đỉnh của chu trình vừa phát hiện thành một đỉnh.
    Điều này có nghĩa là ta đã có độ phức tạp tỷ lệ với độ dài chu trình, nghĩa là ta cũng có thể dùng bất kỳ thuật toán LCA nào có độ phức tạp tỷ lệ với độ dài, và không cần dùng thuật toán nhanh nào.
  
    Vì mọi thông tin về cấu trúc cây đều có sẵn trong mảng tổ tiên `par[]`, thuật toán LCA hợp lý duy nhất là như sau:
    đánh dấu các đỉnh $a$ và $b$ là đã thăm, rồi đi đến các tổ tiên `par[a]` và `par[b]` của chúng và đánh dấu, sau đó đi tiếp đến các tổ tiên của chúng, cứ thế cho đến khi ta đến một đỉnh đã được đánh dấu.
    Đỉnh đó chính là LCA mà ta đang tìm, và ta có thể tìm các đỉnh trên chu trình bằng cách đi lại đường đi từ $a$ và $b$ đến LCA lần nữa.
  
    Rõ ràng độ phức tạp của thuật toán này tỷ lệ với độ dài của chu trình cần tìm.
  
  * Nén chu trình khi thêm một cạnh mới $(a, b)$ trong cây.
  
    Ta cần tạo một thành phần liên thông 2-cạnh mới, gồm tất cả các đỉnh của chu trình vừa phát hiện (bản thân chu trình phát hiện được cũng có thể gồm một số thành phần liên thông 2-cạnh, nhưng điều đó không thay đổi gì).
    Ngoài ra cần nén chúng sao cho cấu trúc cây không bị xáo trộn, và tất cả các con trỏ `par[]` cùng hai DSU vẫn đúng.
  
    Cách dễ nhất để đạt được điều này là nén tất cả các đỉnh của chu trình về LCA của chúng.
    Thực ra LCA là đỉnh cao nhất, tức là con trỏ tổ tiên `par[]` của nó giữ nguyên.
    Với tất cả các đỉnh còn lại của chu trình thì không cần cập nhật tổ tiên, vì các đỉnh này đơn giản là không còn tồn tại nữa.
    Nhưng trong DSU của các thành phần liên thông 2-cạnh, tất cả các đỉnh này sẽ chỉ đơn giản trỏ về LCA.
  
    Ta sẽ cài đặt DSU của các thành phần liên thông 2-cạnh mà không có tối ưu Union by Rank, do đó ta sẽ có độ phức tạp trung bình $O(\log n)$ cho mỗi truy vấn.
    Để đạt độ phức tạp trung bình $O(1)$ cho mỗi truy vấn, ta cần hợp các đỉnh của chu trình theo Union by Rank, rồi gán `par[]` cho phù hợp.

## Cài đặt { #implementation }

Dưới đây là cài đặt cuối cùng của toàn bộ thuật toán.

Như đã đề cập, vì sự đơn giản, DSU của các thành phần liên thông 2-cạnh được viết mà không có Union by Rank, do đó độ phức tạp thu được sẽ là $O(\log n)$ trung bình.

Ngoài ra trong cài đặt này, bản thân các cầu không được lưu, chỉ lưu số lượng của chúng trong `bridges`.
Tuy nhiên tạo một `set` chứa tất cả các cầu cũng không khó.

Ban đầu bạn gọi hàm `init()`, hàm này khởi tạo hai DSU (tạo một tập riêng cho mỗi đỉnh, và đặt kích thước bằng một), đồng thời đặt các tổ tiên `par`.

Hàm chính là `add_edge(a, b)`, hàm này xử lý và thêm một cạnh mới.

```cpp
vector<int> par, dsu_2ecc, dsu_cc, dsu_cc_size;
int bridges;
int lca_iteration;
vector<int> last_visit;
 
void init(int n) {
    par.resize(n);
    dsu_2ecc.resize(n);
    dsu_cc.resize(n);
    dsu_cc_size.resize(n);
    lca_iteration = 0;
    last_visit.assign(n, 0);
    for (int i=0; i<n; ++i) {
        dsu_2ecc[i] = i;
        dsu_cc[i] = i;
        dsu_cc_size[i] = 1;
        par[i] = -1;
    }
    bridges = 0;
}
 
int find_2ecc(int v) {
    if (v == -1)
        return -1;
    return dsu_2ecc[v] == v ? v : dsu_2ecc[v] = find_2ecc(dsu_2ecc[v]);
}
 
int find_cc(int v) {
    v = find_2ecc(v);
    return dsu_cc[v] == v ? v : dsu_cc[v] = find_cc(dsu_cc[v]);
}
 
void make_root(int v) {
    int root = v;
    int child = -1;
    while (v != -1) {
        int p = find_2ecc(par[v]);
        par[v] = child;
        dsu_cc[v] = root;
        child = v;
        v = p;
    }
    dsu_cc_size[root] = dsu_cc_size[child];
}

void merge_path (int a, int b) {
    ++lca_iteration;
    vector<int> path_a, path_b;
    int lca = -1;
    while (lca == -1) {
        if (a != -1) {
            a = find_2ecc(a);
            path_a.push_back(a);
            if (last_visit[a] == lca_iteration){
                lca = a;
                break;
                }
            last_visit[a] = lca_iteration;
            a = par[a];
        }
        if (b != -1) {
            b = find_2ecc(b);
            path_b.push_back(b);
            if (last_visit[b] == lca_iteration){
                lca = b;
                break;
                }
            last_visit[b] = lca_iteration;
            b = par[b];
        }
        
    }

    for (int v : path_a) {
        dsu_2ecc[v] = lca;
        if (v == lca)
            break;
        --bridges;
    }
    for (int v : path_b) {
        dsu_2ecc[v] = lca;
        if (v == lca)
            break;
        --bridges;
    }
}
 
void add_edge(int a, int b) {
    a = find_2ecc(a);
    b = find_2ecc(b);
    if (a == b)
        return;
 
    int ca = find_cc(a);
    int cb = find_cc(b);

    if (ca != cb) {
        ++bridges;
        if (dsu_cc_size[ca] > dsu_cc_size[cb]) {
            swap(a, b);
            swap(ca, cb);
        }
        make_root(a);
        par[a] = dsu_cc[a] = b;
        dsu_cc_size[cb] += dsu_cc_size[a];
    } else {
        merge_path(a, b);
    }
}
```

DSU của các thành phần liên thông 2-cạnh được lưu trong vector `dsu_2ecc`, và hàm trả về phần tử đại diện là `find_2ecc(v)`.
Hàm này được dùng nhiều lần trong phần còn lại của mã, vì sau khi nén nhiều đỉnh thành một thì tất cả các đỉnh đó không còn tồn tại nữa, mà chỉ có phần tử đại diện mới có tổ tiên `par` đúng trong rừng các thành phần liên thông 2-cạnh.

DSU của các thành phần liên thông được lưu trong vector `dsu_cc`, và có thêm vector `dsu_cc_size` để lưu kích thước các thành phần.
Hàm `find_cc(v)` trả về phần tử đại diện của thành phần liên thông (thực ra là gốc của cây).

Thao tác đổi gốc cây `make_root(v)` hoạt động như mô tả ở trên:
nó đi từ đỉnh $v$ qua các tổ tiên lên đến đỉnh gốc, mỗi lần đảo ngược con trỏ tổ tiên `par` theo hướng ngược lại.
Liên kết đến phần tử đại diện của thành phần liên thông `dsu_cc` cũng được cập nhật, để nó trỏ về đỉnh gốc mới.
Sau khi đổi gốc, ta phải gán cho gốc mới kích thước đúng của thành phần liên thông.
Đồng thời ta phải cẩn thận gọi `find_2ecc()` để lấy phần tử đại diện của thành phần liên thông 2-cạnh, chứ không phải một đỉnh khác nào đó đã bị nén.

Hàm tìm và nén chu trình `merge_path(a, b)` cũng được cài đặt như mô tả ở trên.
Nó tìm LCA của $a$ và $b$ bằng cách đi lên từ hai đỉnh này song song, cho đến khi gặp một đỉnh lần thứ hai.
Vì mục đích hiệu quả, ta chọn một định danh duy nhất cho mỗi lần gọi tìm LCA, và đánh dấu các đỉnh đã đi qua bằng nó.
Cách này chạy trong $O(1)$, trong khi các cách khác như dùng $set$ thì kém hiệu quả hơn.
Các đường đi đã đi qua được lưu trong hai vector `path_a` và `path_b`, và ta dùng chúng để đi qua lần thứ hai cho đến LCA, nhờ đó thu được tất cả các đỉnh của chu trình.
Tất cả các đỉnh của chu trình được nén bằng cách gắn chúng vào LCA, do đó độ phức tạp trung bình là $O(\log n)$ (vì ta không dùng Union by Rank).
Tất cả các cạnh ta đi qua đều đã là cầu, nên ta trừ đi 1 cho mỗi cạnh trong chu trình.

Cuối cùng, hàm truy vấn `add_edge(a, b)` xác định các thành phần liên thông mà hai đỉnh $a$ và $b$ thuộc về.
Nếu chúng nằm trong hai thành phần liên thông khác nhau, thì cây nhỏ hơn được đổi gốc rồi gắn vào cây lớn hơn.
Ngược lại nếu các đỉnh $a$ và $b$ nằm trong cùng một cây, nhưng ở hai thành phần liên thông 2-cạnh khác nhau, thì hàm `merge_path(a, b)` được gọi, hàm này sẽ phát hiện chu trình và nén nó thành một thành phần liên thông 2-cạnh.
