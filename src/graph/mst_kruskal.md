---
tags:
  - Translated
e_maxx_link: mst_kruskal
---

# Cây khung nhỏ nhất — Thuật toán Kruskal { #minimum-spanning-tree-kruskals-algorithm }

Cho một đồ thị vô hướng có trọng số.
Ta muốn tìm một cây con của đồ thị này nối tất cả các đỉnh (tức là một cây khung) và có trọng số nhỏ nhất (tức là tổng trọng số của tất cả các cạnh là nhỏ nhất) trong số tất cả các cây khung có thể.
Cây khung này được gọi là cây khung nhỏ nhất.

Trong hình bên trái bạn có thể thấy một đồ thị vô hướng có trọng số, và trong hình bên phải bạn có thể thấy cây khung nhỏ nhất tương ứng.

![Đồ thị ngẫu nhiên](MST_before.png) ![MST của đồ thị này](MST_after.png)

Bài viết này sẽ bàn về một số sự kiện quan trọng liên quan đến cây khung nhỏ nhất, rồi đưa ra cài đặt đơn giản nhất của thuật toán Kruskal để tìm cây khung nhỏ nhất.

## Tính chất của cây khung nhỏ nhất { #properties-of-the-minimum-spanning-tree }

* Cây khung nhỏ nhất của một đồ thị là duy nhất nếu trọng số của tất cả các cạnh là khác nhau. Ngược lại, có thể có nhiều cây khung nhỏ nhất.
  (Các thuật toán cụ thể thường xuất ra một trong các cây khung nhỏ nhất có thể).
* Nếu tất cả trọng số cạnh là dương, cây khung nhỏ nhất cũng là cây có tích trọng số các cạnh nhỏ nhất.
  (Có thể chứng minh bằng cách thay mỗi trọng số cạnh bằng logarit của nó; điều này bảo toàn thứ tự của trọng số các cạnh).
* Trong cây khung nhỏ nhất của một đồ thị, trọng số lớn nhất của một cạnh là nhỏ nhất có thể trong số tất cả các cây khung có thể của đồ thị đó.
  (Điều này suy ra từ tính đúng đắn của thuật toán Kruskal).
* Cây khung lớn nhất (cây khung có tổng trọng số các cạnh là lớn nhất) của một đồ thị có thể được thu theo cách tương tự như cây khung nhỏ nhất, bằng cách đổi dấu các trọng số của tất cả các cạnh sang dấu ngược rồi áp dụng một trong các thuật toán cây khung nhỏ nhất.

## Thuật toán Kruskal { #kruskals-algorithm }

Thuật toán này được Joseph Bernard Kruskal, Jr. mô tả vào năm 1956.

Thuật toán Kruskal ban đầu đặt tất cả các nút của đồ thị gốc ở trạng thái cô lập với nhau, tạo thành một rừng gồm các cây một nút, rồi dần dần hợp nhất các cây này, kết hợp ở mỗi vòng lặp bất kỳ hai trong tất cả các cây bằng một cạnh nào đó của đồ thị gốc. Trước khi thực thi thuật toán, tất cả các cạnh được sắp xếp theo trọng số (theo thứ tự không giảm). Sau đó bắt đầu quá trình hợp nhất: lấy tất cả các cạnh từ đầu đến cuối (theo thứ tự đã sắp xếp), và nếu hai đầu của cạnh được chọn hiện tại thuộc các cây con khác nhau, các cây con này được kết hợp, và cạnh được thêm vào đáp án. Nếu đồ thị liên thông, sau khi duyệt qua tất cả các cạnh, tất cả các đỉnh sẽ thuộc cùng một cây con và ta thu được một cây khung nhỏ nhất. Nếu đồ thị mất liên thông, cùng thủ tục đó sẽ tạo ra một rừng khung nhỏ nhất thay thế.

## Cài đặt đơn giản nhất { #the-simplest-implementation }

Mã sau cài đặt trực tiếp thuật toán đã mô tả ở trên, và có độ phức tạp thời gian $O(M \log M + N^2)$.
Sắp xếp các cạnh cần $O(M \log N)$ (tương đương $O(M \log M)$) phép toán.
Thông tin về cây con mà một đỉnh thuộc về được duy trì bằng mảng `tree_id[]` — với mỗi đỉnh `v`, `tree_id[v]` lưu số của cây mà `v` thuộc về.
Với mỗi cạnh, việc nó có hai đầu thuộc các cây khác nhau có thể được xác định trong $O(1)$.
Cuối cùng, phép hợp nhất hai cây được thực hiện trong $O(N)$ bằng một lượt duyệt đơn giản qua mảng `tree_id[]`.
Vì tổng số phép hợp nhất là $N-1$, ta thu được hành vi tiệm cận $O(M \log N + N^2)$.

```cpp
struct Edge {
    int u, v, weight;
    bool operator<(Edge const& other) {
        return weight < other.weight;
    }
};

int n;
vector<Edge> edges;

int cost = 0;
vector<int> tree_id(n);
vector<Edge> result;
for (int i = 0; i < n; i++)
    tree_id[i] = i;

sort(edges.begin(), edges.end());
   
for (Edge e : edges) {
    if (tree_id[e.u] != tree_id[e.v]) {
        cost += e.weight;
        result.push_back(e);

        int old_id = tree_id[e.u], new_id = tree_id[e.v];
        for (int i = 0; i < n; i++) {
            if (tree_id[i] == old_id)
                tree_id[i] = new_id;
        }
    }
}
```

## Chứng minh tính đúng đắn { #proof-of-correctness }

Tại sao thuật toán Kruskal cho ta kết quả đúng?

Nếu đồ thị gốc liên thông, thì đồ thị kết quả cũng sẽ liên thông.
Vì nếu không sẽ có hai thành phần có thể được nối bởi ít nhất một cạnh. Dù vậy điều này không thể xảy ra, vì Kruskal sẽ đã chọn một trong các cạnh đó, vì các id của các thành phần là khác nhau.
Đồ thị kết quả cũng không chứa chu trình nào, vì ta cấm điều này một cách tường minh trong thuật toán.
Vì vậy thuật toán tạo ra một cây khung.

Vậy tại sao thuật toán này cho ta một cây khung nhỏ nhất?

Ta có thể chứng minh mệnh đề “nếu $F$ là một tập cạnh được thuật toán chọn ở bất kỳ giai đoạn nào trong thuật toán, thì tồn tại một MST chứa tất cả các cạnh của $F$” bằng quy nạp.

Mệnh đề hiển nhiên đúng ở đầu, tập rỗng là tập con của bất kỳ MST nào.

Bây giờ giả sử $F$ là một tập cạnh nào đó ở một giai đoạn bất kỳ của thuật toán, $T$ là một MST chứa $F$ và $e$ là cạnh mới ta muốn thêm bằng Kruskal.

Nếu $e$ tạo ra chu trình, thì ta không thêm nó, và do đó mệnh đề vẫn đúng sau bước này.

Trong trường hợp $T$ đã chứa $e$, mệnh đề cũng đúng sau bước này.

Trong trường hợp $T$ không chứa cạnh $e$, thì $T + e$ sẽ chứa một chu trình $C$.
Chu trình này sẽ chứa ít nhất một cạnh $f$ không thuộc $F$.
Tập cạnh $T - f + e$ cũng sẽ là một cây khung.
Lưu ý rằng trọng số của $f$ không thể nhỏ hơn trọng số của $e$, vì nếu không Kruskal sẽ đã chọn $f$ trước đó.
Nó cũng không thể có trọng số lớn hơn, vì điều đó sẽ làm tổng trọng số của $T - f + e$ nhỏ hơn tổng trọng số của $T$, điều không thể vì $T$ đã là một MST.
Điều này nghĩa là trọng số của $e$ phải bằng trọng số của $f$.
Vì vậy $T - f + e$ cũng là một MST, và nó chứa tất cả các cạnh của $F + e$.
Vậy ở đây cũng mệnh đề vẫn được thỏa sau bước này.

Điều này chứng minh mệnh đề.
Nghĩa là sau khi duyệt qua tất cả các cạnh, tập cạnh kết quả sẽ liên thông, và sẽ được chứa trong một MST, nghĩa là nó đã phải là một MST.

## Cài đặt cải tiến { #improved-implementation }

Ta có thể dùng cấu trúc dữ liệu [**Disjoint Set Union** (DSU)](../data_structures/disjoint_set_union.md) để viết một cài đặt nhanh hơn của thuật toán Kruskal với độ phức tạp thời gian khoảng $O(M \log N)$. [Bài viết này](mst_kruskal_with_dsu.md) trình bày chi tiết cách tiếp cận như vậy.

## Bài tập { #practice-problems }

* [SPOJ - Koicost](http://www.spoj.com/problems/KOICOST/)
* [SPOJ - MaryBMW](http://www.spoj.com/problems/MARYBMW/)
* [Codechef - Fullmetal Alchemist](https://www.codechef.com/ICL2016/problems/ICL16A)
* [Codeforces - Edges in MST](http://codeforces.com/contest/160/problem/D)
* [UVA 12176 - Bring Your Own Horse](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=3328)
* [UVA 10600 - ACM Contest and Blackout](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=1541)
* [UVA 10724 - Road Construction](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=1665)
* [Hackerrank - Roads in HackerLand](https://www.hackerrank.com/contests/june-world-codesprint/challenges/johnland/problem)
* [UVA 11710 - Expensive subway](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2757)
* [Codechef - Chefland and Electricity](https://www.codechef.com/problems/CHEFELEC)
* [UVA 10307 - Killing Aliens in Borg Maze](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=1248)
* [Codeforces - Flea](http://codeforces.com/problemset/problem/32/C)
* [Codeforces - Igon in Museum](http://codeforces.com/problemset/problem/598/D)
* [Codeforces - Hongcow Builds a Nation](http://codeforces.com/problemset/problem/744/A)
* [UVA - 908 - Re-connecting Computer Sites](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=849)
* [UVA 1208 - Oreon](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=3649)
* [UVA 1235 - Anti Brute Force Lock](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=3676)
* [UVA 10034 - Freckles](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=975)
* [UVA 11228 - Transportation system](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=2169)
* [UVA 11631 - Dark roads](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2678)
* [UVA 11733 - Airports](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2833)
* [UVA 11747 - Heavy Cycle Edges](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=2847)
* [SPOJ - Blinet](http://www.spoj.com/problems/BLINNET/)
* [SPOJ - Help the Old King](http://www.spoj.com/problems/IITKWPCG/)
* [Codeforces - Hierarchy](http://codeforces.com/contest/17/problem/B)
* [SPOJ - Modems](https://www.spoj.com/problems/EC_MODE/)
* [CSES - Road Reparation](https://cses.fi/problemset/task/1675)
* [CSES - Road Construction](https://cses.fi/problemset/task/1676)
