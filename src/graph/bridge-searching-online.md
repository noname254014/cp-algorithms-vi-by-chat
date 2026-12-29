---
tags:
  - Translated
e_maxx_link: bridge_searching_online
---

# Tìm cầu trực tuyến { #finding-bridges-online }

Ta được cho một đồ thị vô hướng.
Cầu (bridge) là một cạnh mà việc xóa nó làm đồ thị mất liên thông (hoặc, chính xác hơn, làm tăng số thành phần liên thông).
Nhiệm vụ của ta là tìm tất cả các cầu trong đồ thị đã cho.

Một cách không chính thức, nhiệm vụ này có thể phát biểu như sau:
ta phải tìm tất cả các con đường "quan trọng" trên bản đồ đường đã cho, tức là những con đường mà việc xóa bất kỳ một trong số chúng sẽ khiến một số thành phố không thể đi tới từ các thành phố khác.

Đã có bài viết [Tìm cầu trong $O(N+M)$](bridge-searching.md) giải quyết nhiệm vụ này bằng cách duyệt [Tìm kiếm theo chiều sâu](depth-first-search.md).
Thuật toán đó sẽ phức tạp hơn nhiều, nhưng nó có một ưu điểm lớn:
thuật toán được mô tả trong bài viết này hoạt động trực tuyến (online), nghĩa là đồ thị đầu vào không cần phải biết trước.
Các cạnh được thêm vào từng cạnh một, và sau mỗi lần thêm, thuật toán tính lại tất cả các cầu trong đồ thị hiện tại.
Nói cách khác, thuật toán được thiết kế để hoạt động hiệu quả trên một đồ thị động, thay đổi liên tục.

Phát biểu chặt chẽ hơn của bài toán như sau:
Ban đầu đồ thị rỗng và gồm $n$ đỉnh.
Sau đó ta nhận các cặp đỉnh $(a, b)$, biểu thị một cạnh được thêm vào đồ thị.
Sau mỗi cạnh nhận được, tức là sau khi thêm mỗi cạnh, hãy xuất ra số cầu hiện tại trong đồ thị.

Cũng có thể duy trì danh sách tất cả các cầu cũng như hỗ trợ tường minh các thành phần liên thông 2-cạnh.

Thuật toán mô tả bên dưới chạy trong thời gian $O(n \log n + m)$, trong đó $m$ là số cạnh.
Thuật toán dựa trên cấu trúc dữ liệu [Disjoint Set Union](../data_structures/disjoint_set_union.md).
Tuy nhiên, cài đặt trong bài viết này chạy trong thời gian $O(n \log n + m \log n)$, vì nó dùng phiên bản DSU đơn giản hóa không có Union by Rank.

## Thuật toán { #algorithm }

Trước tiên hãy định nghĩa thành phần liên thông $k$-cạnh:
đó là một thành phần liên thông vẫn còn liên thông bất cứ khi nào ta xóa ít hơn $k$ cạnh.

Rất dễ thấy rằng các cầu chia đồ thị thành các thành phần liên thông 2-cạnh.
Nếu ta nén mỗi thành phần liên thông 2-cạnh thành một đỉnh và chỉ giữ các cầu làm cạnh trong đồ thị đã nén, ta thu được một đồ thị không có chu trình, tức là một rừng.

Thuật toán mô tả bên dưới duy trì tường minh rừng này cũng như các thành phần liên thông 2-cạnh.

Rõ ràng ban đầu, khi đồ thị rỗng, nó chứa $n$ thành phần liên thông 2-cạnh, vốn không liên kết với nhau.

Khi thêm cạnh tiếp theo $(a, b)$ có thể xảy ra ba tình huống:

*   Cả hai đỉnh $a$ và $b$ nằm trong cùng một thành phần liên thông 2-cạnh — khi đó cạnh này không phải là cầu, và không thay đổi gì trong cấu trúc rừng, nên ta có thể bỏ qua cạnh này.

    Vậy trong trường hợp này số cầu không đổi.

*   Các đỉnh $a$ và $b$ nằm trong các thành phần liên thông hoàn toàn khác nhau, tức là mỗi đỉnh thuộc một cây khác nhau.
    Trong trường hợp này, cạnh $(a, b)$ trở thành một cầu mới, và hai cây này được hợp nhất thành một (và tất cả các cầu cũ vẫn giữ nguyên).

    Vậy trong trường hợp này số cầu tăng thêm một.

*   Các đỉnh $a$ và $b$ nằm trong cùng một thành phần liên thông, nhưng ở các thành phần liên thông 2-cạnh khác nhau.
    Trong trường hợp này, cạnh này tạo thành một chu trình cùng với một số cầu cũ.
    Tất cả các cầu này ngừng là cầu, và chu trình thu được phải được nén thành một thành phần liên thông 2-cạnh mới.

    Vậy trong trường hợp này số cầu giảm đi một hoặc nhiều.

Do đó, toàn bộ bài toán được quy về việc cài đặt hiệu quả tất cả các phép toán này trên rừng các thành phần liên thông 2-cạnh.

## Cấu trúc dữ liệu lưu trữ rừng { #data-structures-for-storing-the-forest }

Cấu trúc dữ liệu duy nhất ta cần là [Disjoint Set Union](../data_structures/disjoint_set_union.md).
Thực tế ta sẽ tạo hai bản sao của cấu trúc này:
một bản để duy trì các thành phần liên thông, bản kia để duy trì các thành phần liên thông 2-cạnh.
Và ngoài ra, ta lưu trữ cấu trúc của các cây trong rừng các thành phần liên thông 2-cạnh thông qua các con trỏ:
Mỗi thành phần liên thông 2-cạnh sẽ lưu chỉ số `par[]` của tổ tiên của nó trong cây.

Bây giờ ta sẽ lần lượt phân tích mọi phép toán mà ta cần học cách cài đặt:

  * Kiểm tra xem hai đỉnh có nằm trong cùng thành phần liên thông / 2-cạnh hay không.
    Điều này được thực hiện bằng thuật toán DSU thông thường, ta chỉ cần tìm và so sánh các đại diện của các DSU.
  
  * Hợp nhất hai cây cho một cạnh $(a, b)$ nào đó.
    Vì có thể xảy ra trường hợp cả đỉnh $a$ lẫn đỉnh $b$ đều không phải là gốc của cây của chúng, cách duy nhất để nối hai cây này là phải định gốc lại một trong số chúng.
    Ví dụ, ta có thể định gốc lại cây của đỉnh $a$, rồi gắn nó vào cây kia bằng cách đặt tổ tiên của $a$ thành $b$.
  

    Tuy nhiên, câu hỏi về hiệu quả của phép toán định gốc lại nảy sinh:
    để định gốc lại cây có gốc $r$ sang đỉnh $v$, cần phải duyệt tất cả các đỉnh trên đường đi giữa $v$ và $r$ và đảo ngược hướng các con trỏ `par[]`, đồng thời thay đổi các tham chiếu đến tổ tiên trong DSU chịu trách nhiệm các thành phần liên thông.
  
    Vậy, chi phí định gốc lại là $O(h)$, trong đó $h$ là chiều cao của cây.
    Ta có thể đưa ra ước lượng tệ hơn nữa rằng chi phí là $O(\text{size})$, trong đó $\text{size}$ là số đỉnh trong cây.
    Độ phức tạp cuối cùng sẽ không khác.
  
    Bây giờ ta áp dụng một kỹ thuật chuẩn: ta định gốc lại cây chứa ít đỉnh hơn.
    Khi đó, trực giác cho thấy trường hợp xấu nhất là khi hai cây có kích thước gần bằng nhau được hợp nhất, nhưng kết quả là một cây có kích thước gấp đôi.
    Điều này không cho phép tình huống này xảy ra nhiều lần.
  
    Nói chung, tổng chi phí có thể viết dưới dạng một truy hồi:
    
    \[ T(n) = \max_{k = 1 \ldots n-1} \left\{ T(k) + T(n - k) + O(\min(k, n - k))\right\} \]
    
    $T(n)$ là số phép toán cần thiết để thu được một cây có $n$ đỉnh bằng cách định gốc lại và hợp nhất các cây.
    Một cây kích thước $n$ có thể được tạo ra bằng cách hợp nhất hai cây nhỏ hơn có kích thước $k$ và $n - k$.
    Truy hồi này có nghiệm $T(n) = O (n \log n)$.
  
    Vậy, tổng thời gian dành cho tất cả các phép toán định gốc lại sẽ là $O(n \log n)$ nếu ta luôn định gốc lại cây nhỏ hơn trong hai cây.
  
    Ta sẽ phải duy trì kích thước của mỗi thành phần liên thông, nhưng cấu trúc dữ liệu DSU cho phép điều này một cách dễ dàng.
  
  * Tìm chu trình được tạo thành khi thêm cạnh mới $(a, b)$.
    Vì $a$ và $b$ đã được kết nối trong cây, ta cần tìm [Tổ tiên chung thấp nhất](lca.md) của các đỉnh $a$ và $b$.
    Chu trình sẽ gồm các đường đi từ $b$ đến LCA, từ LCA đến $a$ và cạnh từ $a$ đến $b$.
  
    Sau khi tìm được chu trình, ta nén tất cả các đỉnh của chu trình đã phát hiện thành một đỉnh.
    Điều này có nghĩa là ta đã có độ phức tạp tỉ lệ với chiều dài chu trình, nghĩa là ta cũng có thể dùng bất kỳ thuật toán LCA nào tỉ lệ với chiều dài, và không cần dùng thuật toán nhanh nào.
  
    Vì tất cả thông tin về cấu trúc cây đều có sẵn trong mảng tổ tiên `par[]`, thuật toán LCA hợp lý duy nhất là thuật toán sau:
    đánh dấu các đỉnh $a$ và $b$ là đã thăm, rồi ta đi lên các tổ tiên `par[a]` và `par[b]` và đánh dấu chúng, rồi tiếp tục lên các tổ tiên của chúng và cứ thế, cho đến khi ta gặp một đỉnh đã được đánh dấu.
    Đỉnh này chính là LCA mà ta đang tìm, và ta có thể tìm các đỉnh trên chu trình bằng cách duyệt lại đường đi từ $a$ và $b$ đến LCA.
  
    Rõ ràng độ phức tạp của thuật toán này tỉ lệ với chiều dài của chu trình mong muốn.
  
  * Nén chu trình khi thêm cạnh mới $(a, b)$ trong một cây.
  
    Ta cần tạo một thành phần liên thông 2-cạnh mới, gồm tất cả các đỉnh của chu trình đã phát hiện (bản thân chu trình đã phát hiện cũng có thể gồm một số thành phần liên thông 2-cạnh, nhưng điều này không thay đổi gì).
    Ngoài ra cần nén chúng theo cách sao cho cấu trúc cây không bị phá vỡ, và tất cả các con trỏ `par[]` cũng như hai DSU vẫn đúng.
  
    Cách dễ nhất để đạt được điều này là nén tất cả các đỉnh của chu trình về LCA của chúng.
    Thực tế, LCA là đỉnh cao nhất, tức là con trỏ tổ tiên `par[]` của nó giữ nguyên không đổi.
    Với tất cả các đỉnh khác của chu trình, các tổ tiên không cần cập nhật, vì các đỉnh này đơn giản là ngừng tồn tại.
    Nhưng trong DSU của các thành phần liên thông 2-cạnh, tất cả các đỉnh này sẽ đơn giản trỏ về LCA.
  
    Ta sẽ cài đặt DSU của các thành phần liên thông 2-cạnh không có tối ưu Union by rank, do đó ta sẽ đạt độ phức tạp $O(\log n)$ trung bình trên mỗi truy vấn.
    Để đạt độ phức tạp $O(1)$ trung bình trên mỗi truy vấn, ta cần hợp nhất các đỉnh của chu trình theo Union by rank, rồi gán `par[]` tương ứng.

## Cài đặt { #implementation }

Dưới đây là cài đặt cuối cùng của toàn bộ thuật toán.

Như đã đề cập trước đó, vì mục đích đơn giản, DSU của các thành phần liên thông 2-cạnh được viết không có Union by rank, do đó độ phức tạp thu được sẽ là $O(\log n)$ trung bình.

Cũng trong cài đặt này, bản thân các cầu không được lưu trữ, chỉ có số lượng của chúng `bridges`.
Tuy nhiên, không khó để tạo một `set` chứa tất cả các cầu.

Ban đầu ta gọi hàm `init()`, hàm này khởi tạo hai DSU (tạo một tập riêng cho mỗi đỉnh, và đặt kích thước bằng một), và đặt các tổ tiên `par`.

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

DSU của các thành phần liên thông 2-cạnh được lưu trong vector `dsu_2ecc`, và hàm trả về đại diện là `find_2ecc(v)`.
Hàm này được dùng nhiều lần trong phần còn lại của mã, vì sau khi nén nhiều đỉnh thành một, tất cả các đỉnh đó ngừng tồn tại, và thay vào đó chỉ có đỉnh đứng đầu mới có tổ tiên `par` đúng trong rừng các thành phần liên thông 2-cạnh.

DSU của các thành phần liên thông được lưu trong vector `dsu_cc`, và còn có thêm vector `dsu_cc_size` để lưu kích thước các thành phần.
Hàm `find_cc(v)` trả về đỉnh đứng đầu của thành phần liên thông (thực chất là gốc của cây).

Phép định gốc lại cây `make_root(v)` hoạt động như đã mô tả ở trên:
nó duyệt từ đỉnh $v$ qua các tổ tiên lên đến đỉnh gốc, mỗi lần đảo ngược con trỏ tổ tiên `par` theo hướng ngược lại.
Liên kết đến đại diện của thành phần liên thông `dsu_cc` cũng được cập nhật, sao cho nó trỏ đến đỉnh gốc mới.
Sau khi định gốc lại, ta phải gán cho gốc mới kích thước đúng của thành phần liên thông.
Cũng phải cẩn thận gọi `find_2ecc()` để lấy đại diện của thành phần liên thông 2-cạnh, thay vì một đỉnh nào khác đã bị nén.

Hàm tìm và nén chu trình `merge_path(a, b)` cũng được cài đặt như đã mô tả ở trên.
Nó tìm LCA của $a$ và $b$ bằng cách nâng các nút này lên song song, cho đến khi ta gặp một đỉnh lần thứ hai.
Vì mục đích hiệu quả, ta chọn một định danh duy nhất cho mỗi lần gọi tìm LCA, và đánh dấu các đỉnh đã duyệt bằng nó.
Cách này chạy trong $O(1)$, trong khi các cách khác như dùng $set$ hoạt động kém hơn.
Các đường đi đã đi qua được lưu trong các vector `path_a` và `path_b`, và ta dùng chúng để duyệt lại lần thứ hai lên đến LCA, qua đó thu được tất cả các đỉnh của chu trình.
Tất cả các đỉnh của chu trình được nén bằng cách gắn chúng vào LCA, do đó độ phức tạp trung bình là $O(\log n)$ (vì ta không dùng Union by rank).
Tất cả các cạnh ta đi qua đều là cầu, nên ta trừ 1 cho mỗi cạnh trong chu trình.

Cuối cùng, hàm truy vấn `add_edge(a, b)` xác định các thành phần liên thông mà các đỉnh $a$ và $b$ nằm trong.
Nếu chúng nằm trong các thành phần liên thông khác nhau, thì cây nhỏ hơn được định gốc lại rồi gắn vào cây lớn hơn.
Ngược lại, nếu các đỉnh $a$ và $b$ nằm trong cùng một cây, nhưng ở các thành phần liên thông 2-cạnh khác nhau, thì hàm `merge_path(a, b)` được gọi, hàm này sẽ phát hiện chu trình và nén nó thành một thành phần liên thông 2-cạnh.
