---
tags:
  - Original
---

# Phân rã trọng tâm (Centroid Decomposition) { #centroid-decomposition }

Kiến thức tiên quyết: [Tìm kiếm theo chiều sâu (DFS)](./depth-first-search.md), [Chia để trị (Divide and Conquer)](https://en.wikipedia.org/wiki/Divide-and-conquer_algorithm), [Cây](<https://en.wikipedia.org/wiki/Tree_(graph_theory)>).

## Giới thiệu { #introduction }

**Phân rã trọng tâm (Centroid Decomposition)** là một kỹ thuật chia để trị trên cây. Nó được dùng để giải nhiều bài toán liên quan đến đường đi trong cây, chẳng hạn đếm các đường đi có tính chất nhất định, tìm khoảng cách, hoặc trả lời truy vấn trên các đường đi của cây.

Ý tưởng chính là đệ quy phân rã cây bằng cách tìm **trọng tâm (centroid)** của nó. Đỉnh đặc biệt này, khi bị xóa đi, chia cây thành các thành phần, mỗi thành phần chứa tối đa một nửa số đỉnh của cây ban đầu. Điều này đảm bảo độ sâu đệ quy là logarithm, dẫn đến các thuật toán hiệu quả.

## Tính chất và định nghĩa của trọng tâm { #properties-and-definition-of-a-centroid }

Trước tiên hãy hiểu trọng tâm là gì. **Trọng tâm** của một cây là một đỉnh mà khi xóa nó đi, không có cây con nào chứa quá $\frac{N}{2}$ đỉnh, trong đó $N$ là tổng số đỉnh của cây.

<div align="center">
    <img src="./centroid-definition.png" alt="Centroid Tree" />
</div>

Với một cây bất kỳ có $N$ đỉnh, tồn tại một hoặc hai trọng tâm. Nếu có hai trọng tâm, chúng cũng phải là hai đỉnh kề nhau.

### Sự tồn tại và duy nhất { #existence-and-uniqueness }

**Định lý**: Mọi cây đều có ít nhất một trọng tâm, và tối đa hai trọng tâm. Nếu có hai trọng tâm, chúng phải là hai đỉnh kề nhau.

??? note "Chứng minh"

    _Sự tồn tại_: Bắt đầu từ một đỉnh bất kỳ và liên tục di chuyển đến đứa con có cây con lớn nhất. Dừng lại khi không còn đứa con nào có cây con chứa quá $\frac{N}{2}$ đỉnh. Tại thời điểm này, đỉnh hiện tại $v$ là một trọng tâm vì (1) không có cây con của đứa con nào chứa quá $\frac{N}{2}$ đỉnh (theo điều kiện dừng) (2) phía "cha" (tất cả các đỉnh trừ cây con của $v$ tại thời điểm $v$ còn là đứa con) chứa tối đa $\frac{N}{2}$ đỉnh (nếu không ta đã không di chuyển đến $v$ từ cha).

    Dễ thấy quá trình này luôn kết thúc, chứng minh tồn tại ít nhất một trọng tâm.

    _Tính duy nhất_: Giả sử có hai trọng tâm $u$ và $v$. Xét đường đi giữa chúng. Khi xóa $u$, đỉnh $v$ phải nằm trong một thành phần có tối đa $\frac{N}{2}$ đỉnh. Tương tự, khi xóa $v$, đỉnh $u$ phải nằm trong một thành phần có tối đa $\frac{N}{2}$ đỉnh. Điều này chỉ có thể xảy ra nếu $u$ và $v$ kề nhau; nếu không, xóa một trong hai sẽ đặt đỉnh kia vào một thành phần có quá $\frac{N}{2}$ đỉnh. Điều này mâu thuẫn với phát biểu ban đầu rằng cả hai trọng tâm đều nằm trong một thành phần có tối đa $\frac{N}{2}$ đỉnh. Hơn nữa, nếu tồn tại hai trọng tâm, chúng phải chia cây thành hai thành phần, mỗi thành phần đúng $\frac{N}{2}$ đỉnh, điều chỉ có thể xảy ra khi $N$ là số chẵn.

## Tính chất và định nghĩa của phân rã trọng tâm { #properties-and-definition-of-centroid-decomposition }

"Phân rã" cây về bản chất nghĩa là đệ quy tìm các trọng tâm và tách cây thành các cây con dựa trên các thành phần của trọng tâm. Phép phân rã đệ quy cây thành các thành phần như vậy tạo ra một tập hợp tính chất duy nhất:

1. **Độ sâu phân rã**: Độ sâu là $O(\log N)$ vì mỗi mức ít nhất chia đôi kích thước thành phần.
2. **Bao phủ đường đi**: Mọi đường đi trong cây đều đi qua trọng tâm của một số thành phần trong phân rã.

### Độ sâu phân rã { #decomposition-depth }

**Định lý**: Độ sâu, hay số bước, khi dùng phân rã trọng tâm trên một cây bất kỳ là $O(\log N)$.

??? note "Chứng minh"

    Xét một đỉnh $v$ bất kỳ trong cây ban đầu. Ta theo dõi số lần $v$ có thể thuộc một thành phần trong quá trình phân rã.

    Ở mức thứ nhất, $v$ nằm trong một thành phần có kích thước $N$. Khi ta xóa trọng tâm của thành phần này, $v$ kết thúc trong một thành phần có kích thước tối đa $\frac{N}{2}$ (theo tính chất cân bằng).

    Ở mức thứ hai, $v$ nằm trong một thành phần có kích thước tối đa $\frac{N}{2}$. Xóa trọng tâm của thành phần này đưa $v$ vào một thành phần có kích thước tối đa $\frac{N}{4}$.

    Tiếp tục mô thức này, ở mức thứ $k$, $v$ nằm trong một thành phần có kích thước tối đa $\frac{N}{2^{k-1}}$.

    Quá trình phân rã dừng lại khi kích thước thành phần đạt 1. Điều này xảy ra khi $\frac{N}{2^{k-1}} \leq 1$, cho ta $k \leq \log_2 N + 1$.

    Do đó, độ sâu tối đa của cây phân rã trọng tâm là $O(\log N)$.

**Hệ quả**: Vì mỗi đỉnh tham gia tối đa $O(\log N)$ mức phân rã, và ta xử lý mỗi đỉnh một lần ở mỗi mức, các thuật toán dùng phân rã trọng tâm thường có độ phức tạp thời gian là nhân tố $O(\log N)$ với công việc thực hiện trên mỗi đỉnh ở mỗi mức.

### Bao phủ đường đi { #path-coverage }

**Định lý**: Mọi đường đi trong cây ban đầu đều đi qua trọng tâm của một số thành phần trong phân rã.

??? note "Chứng minh"

    Xét một đường đi $P$ bất kỳ từ đỉnh $u$ đến đỉnh $v$ trong cây ban đầu. Ta cần chứng minh đường đi này đi qua ít nhất một trọng tâm được chọn trong quá trình phân rã.

    Ta chứng minh bằng quy nạp trên quá trình phân rã.

    _Trường hợp cơ sở_: Ở mức phân rã thứ nhất, ta chọn trọng tâm $c_1$ của toàn bộ cây. Nếu đường đi $P$ đi qua $c_1$, ta xong.

    _Trường hợp quy nạp_: Giả sử đường đi $P$ không đi qua $c_1$. Khi xóa $c_1$, cây tách thành nhiều thành phần. Vì $P$ là một đường đi liên thông, cả $u$ lẫn $v$ phải nằm trong cùng một thành phần $C$ sau khi xóa $c_1$ (nếu không, $P$ buộc phải đi qua $c_1$ để nối chúng, mâu thuẫn với giả thiết).

    Giờ ta đệ quy phân rã thành phần $C$. Theo giả thiết quy nạp áp dụng cho thành phần $C$, đường đi $P$ (nằm trọn trong $C$) phải đi qua trọng tâm của một số thành phần trong phân rã của $C$.

    Quá trình này tiếp tục cho đến khi ta tìm được một trọng tâm mà $P$ đi qua. Quá trình phải kết thúc vì ở mỗi mức, thành phần chứa $P$ nhỏ đi nghiêm ngặt (theo tính chất cân bằng), và cuối cùng thu về một cạnh hoặc một đỉnh đơn lẻ.

**Hệ quả**: Tính chất này là nền tảng cho tính đúng đắn của các thuật toán phân rã trọng tâm. Nó đảm bảo rằng khi ta xử lý mọi đường đi đi qua mỗi trọng tâm, ta bao phủ tất cả các đường đi có thể trong cây đúng một lần ở một mức nào đó của phân rã. Đây là lý do phân rã trọng tâm có thể giải hiệu quả các bài toán liên quan đến đường đi: mọi đường đi được xét đúng một lần, ở mức mà nó lần đầu gặp một trọng tâm.

## Tìm một trọng tâm { #finding-a-centroid }

Để tìm trọng tâm của một cây một cách hiệu quả:

1. Tính kích thước cây con cho tất cả các đỉnh bằng Tìm kiếm theo chiều sâu (DFS)
2. Bắt đầu từ một đỉnh bất kỳ
3. Tìm một đứa con $v$ mà cây con của nó chứa quá $\frac{N}{2}$ đỉnh
4. Di chuyển đến $v$ và lặp lại bước 3
5. Nếu không tồn tại đứa con như vậy, đỉnh hiện tại là một trọng tâm

Độ phức tạp thời gian: $O(N)$.

Độ phức tạp bộ nhớ: $O(N)$.

## Mô tả thuật toán { #algorithm-description }

Khi dùng phân rã trọng tâm, quy trình tổng quát như sau:

1. **Tìm trọng tâm** của cây/thành phần hiện tại
2. **Xử lý** mọi đường đi đi qua trọng tâm này và thực hiện mọi tính toán mong muốn
3. **Xóa** trọng tâm (đánh dấu nó là đã dùng)
4. **Đệ quy phân rã** từng cây con thu được

Điều này tạo ra một **cây trọng tâm (centroid tree)**. Mỗi nút trong cây này biểu diễn một trọng tâm từ một giai đoạn phân rã nào đó. Nghĩa là cha của một trọng tâm (bất kỳ nút nào) là trọng tâm được tìm thấy trong thành phần lớn hơn chứa nó. Chiều cao của cây này là $O(\log N)$ như đã chứng minh ở trên.

<div align="center">
    <img src="./CentroidTree.png" alt="Centroid Tree" />
</div>

Ví dụ, trong hình trên ta có một cây trọng tâm. Mỗi nút ở mỗi mức của cây là trọng tâm của thành phần đó (ví dụ gốc là trọng tâm của toàn bộ cây, đứa con ngoài cùng bên trái của gốc là trọng tâm của cây con ngoài cùng bên trái của gốc, v.v.).

## Cài đặt { #implementation }

Đây là một cài đặt phân rã trọng tâm giải một bài toán cụ thể: **đếm tất cả các đường đi trong cây có độ dài đúng $K$**.

Trong bài toán này, ta được cho một cây có $N$ đỉnh và cần đếm có bao nhiêu đường đi có đúng $K$ cạnh. Một đường đi được xác định bởi hai đỉnh phân biệt.

```{.cpp file=centroid_decomposition}
const int MAXN = 1e5;
vector<int> adj[MAXN];
bool removed[MAXN];
int subtree_size[MAXN];
int K;  // Target path length
long long answer = 0;  // Count of paths with length K

int get_subtree_size(int v, int p = -1) {
    subtree_size[v] = 1;
    for (int u : adj[v]) {
        if (u == p || removed[u]) continue;
        subtree_size[v] += get_subtree_size(u, v);
    }
    return subtree_size[v];
}

int get_centroid(int v, int tree_size, int p = -1) {
    for (int u : adj[v]) {
        if (u == p || removed[u]) continue;
        if (subtree_size[u] * 2 > tree_size)
            return get_centroid(u, tree_size, v);
    }
    return v;
}

void get_distances(int v, int p, int dist, vector<int>& distances) {
    if (dist > K) return;
    distances.push_back(dist);
    for (int u : adj[v]) {
        if (u == p || removed[u]) continue;
        get_distances(u, v, dist + 1, distances);
    }
}

void process_centroid(int centroid) {
    unordered_map<int, int> all_distances;
    all_distances[0] = 1;

    for (int u : adj[centroid]) {
        if (removed[u])
            continue;

        vector<int> current_distances;
        get_distances(u, centroid, 1, current_distances);

        for (int d : current_distances) {
            if (K - d >= 0) {
                answer += (all_distances[K - d] ? all_distances[K - d] : 0);
            }
        }

        for (int d : current_distances) {
            if (all_distances.find(d) == all_distances.end())
                all_distances[d] = 0;
            all_distances[d]++;
        }
    }
}

void decompose(int v) {
    int tree_size = get_subtree_size(v);
    int centroid = get_centroid(v, tree_size);

    process_centroid(centroid);

    removed[centroid] = true;

    for (int u : adj[centroid]) {
        if (!removed[u]) {
            decompose(u);
        }
    }
}
```

Mẫu này có thể được điều chỉnh để giải các bài toán khác nhau bằng phân rã trọng tâm. Trong trường hợp cụ thể này, nó giải bài toán đếm tất cả các đường đi có độ dài $K$. Chiến lược là: với mỗi trọng tâm, đếm các đường đi đi qua nó bằng cách tìm các cặp đỉnh ở các cây con khác nhau với khoảng cách $d_1$ và $d_2$ có tổng bằng $K$ (tức là một đường đi đi qua trọng tâm gồm một đỉnh trong một cây con ở khoảng cách $d_1$ từ trọng tâm và một đỉnh trong một cây con khác ở khoảng cách $d_2$, với $d_1 + d_2 = K$). Với mỗi khoảng cách $d$ trong cây con hiện tại, mã đếm có bao nhiêu đỉnh ở khoảng cách $K - d$ trong các cây con trước đó. Tối ưu bỏ qua các khoảng cách vượt quá $K$ để tránh đệ quy không cần thiết.

### Xây dựng cây trọng tâm { #building-the-centroid-tree }

Nếu bạn cần xây dựng một cấu trúc cây trọng tâm tường minh (hữu ích để trả lời truy vấn):

```cpp
int centroid_parent[MAXN];

int decompose(int v, int p = -1) {
    int tree_size = get_subtree_size(v);
    int centroid = get_centroid(v, tree_size);

    centroid_parent[centroid] = p;
    removed[centroid] = true;

    for (int u : adj[centroid]) {
        if (!removed[u]) {
            decompose(u, centroid);
        }
    }

    return centroid;
}
```

## Bài tập luyện tập { #practice-problems }

- [CSES - Finding a Centroid](https://cses.fi/problemset/task/2079) [độ khó: dễ]
- [CSES - Fixed-Length Paths II](https://cses.fi/problemset/task/2081) [độ khó: dễ]
- [Codeforces - Xenia and Tree](http://codeforces.com/problemset/problem/342/E) [độ khó: trung bình]
- [Codeforces - Digit Tree](http://codeforces.com/contest/716/problem/E) [độ khó: trung bình]
- [OJ - Race](https://oj.uz/problem/view/IOI11_race) [độ khó: trung bình]
- [SPOJ - QTREE5](http://www.spoj.com/problems/QTREE5/) [độ khó: khó]
