---
tags:
  - Translated
e_maxx_link: floyd_warshall_algorithm
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/all-pair-shortest-path-floyd-warshall.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Thuật toán Floyd-Warshall {#floyd-warshall-algorithm}

Cho một đồ thị có trọng số $G$ có hướng hoặc không có hướng với các đỉnh $n$.
Nhiệm vụ là tìm độ dài đường đi ngắn nhất $d_{ij}$ giữa mỗi cặp đỉnh $i$ và $j$.

đồ thị có thể có các cạnh trọng số âm, nhưng không có chu kỳ trọng số âm.

Nếu có một chu trình âm như vậy, bạn có thể đi qua chu trình này lặp đi lặp lại, trong mỗi lần lặp lại, chi phí của đường đi sẽ nhỏ hơn.
Vì vậy, bạn có thể tạo một số đường dẫn nhất định nhỏ tùy ý hoặc nói cách khác là đường dẫn ngắn nhất không được xác định.
Điều đó tự động có nghĩa là đồ thị vô hướng không thể có bất kỳ cạnh trọng số âm nào, vì cạnh đó tạo thành một chu kỳ âm và bạn có thể di chuyển qua lại dọc theo cạnh đó bao lâu tùy thích.

Thuật toán này cũng có thể được sử dụng để phát hiện sự hiện diện của các chu kỳ âm.
đồ thị có chu trình âm nếu ở cuối thuật toán, khoảng cách từ đỉnh $v$ đến chính nó là âm.

Thuật toán này đã được công bố đồng thời trong các bài báo của Robert Floyd và Stephen Warshall vào năm 1962.
Tuy nhiên, vào năm 1959, Bernard Roy đã công bố về cơ bản thuật toán tương tự, nhưng việc công bố nó không được chú ý.

## Mô tả thuật toán {#description-of-the-algorithm}

Ý tưởng chính của thuật toán là phân chia quá trình tìm đường đi ngắn nhất giữa hai đỉnh bất kỳ thành một số pha tăng dần.

Hãy đánh số các đỉnh bắt đầu từ 1 đến $n$.
Ma trận khoảng cách là $d[ ][ ]$.

Trước giai đoạn $k$-th ($k = 1 \dots n$), $d[i][j]$ cho bất kỳ đỉnh nào $i$ và $j$ lưu trữ độ dài của đường đi ngắn nhất giữa đỉnh $i$ và đỉnh $j$, chỉ chứa các đỉnh $\{1, 2, ..., k-1\}$ làm các đỉnh bên trong trong đường dẫn.

Nói cách khác, trước giai đoạn $k$-th, giá trị của $d[i][j]$ bằng độ dài của đường đi ngắn nhất từ ​​đỉnh $i$ đến đỉnh $j$, nếu đường dẫn này chỉ được phép đi vào đỉnh có số nhỏ hơn $k$ (điểm bắt đầu và kết thúc của đường dẫn không bị hạn chế bởi thuộc tính này).

Thật dễ dàng để đảm bảo rằng đặc tính này được giữ trong giai đoạn đầu tiên. Đối với $k = 0$, chúng ta có thể lấp đầy ma trận bằng $d[i][j] = w_{i j}$ nếu tồn tại một cạnh giữa $i$ và $j$ bằng trọng số $w_{i j}$ và $d[i][j] = \infty$ nếu không tồn tại cạnh.
Trong thực tế $\infty$ sẽ có giá trị cao.
Như chúng ta sẽ thấy sau, đây là một yêu cầu đối với thuật toán.

Giả sử bây giờ chúng ta đang ở pha $k$-th và chúng ta muốn tính toán ma trận $d[ ][ ]$ sao cho nó đáp ứng các yêu cầu cho pha $(k + 1)$-th.
Chúng ta phải cố định khoảng cách cho một số cặp đỉnh $(i, j)$.
Có hai trường hợp cơ bản khác nhau:

*   Đường đi ngắn nhất từ ​​đỉnh $i$ đến đỉnh $j$ với các đỉnh trong của tập $\{1, 2, \dots, k\}$ trùng với đường đi ngắn nhất với các đỉnh trong của tập $\{1, 2, \dots, k-1\}$.

Trong trường hợp này, $d[i][j]$ sẽ không thay đổi trong quá trình chuyển đổi.

*   Đường đi ngắn nhất với các đỉnh bên trong từ $\{1, 2, \dots, k\}$ ngắn hơn.

Điều này có nghĩa là đường đi mới, ngắn hơn đi qua đỉnh $k$.
Điều này có nghĩa là chúng ta có thể chia đường đi ngắn nhất giữa $i$ và $j$ thành hai đường:
đường dẫn giữa $i$ và $k$, và đường dẫn giữa $k$ và $j$.
Rõ ràng là cả hai đường đi này chỉ sử dụng các đỉnh bên trong của $\{1, 2, \dots, k-1\}$ và là những đường đi ngắn nhất về mặt đó.
Do đó, chúng tôi đã tính toán độ dài của các đường dẫn đó trước đó và chúng tôi có thể tính độ dài của đường đi ngắn nhất giữa $i$ và $j$ là $d[i][k] + d[k][j]$.

Kết hợp hai trường hợp này, chúng ta thấy rằng chúng ta có thể tính toán lại độ dài của tất cả các cặp $(i, j)$ trong pha $k$-th theo cách sau:

$$d_{\text{new}}[i][j] = min(d[i][j], d[i][k] + d[k][j])$$

Do đó, tất cả công việc được yêu cầu trong giai đoạn $k$-th là lặp lại tất cả các cặp đỉnh và tính toán lại độ dài của đường đi ngắn nhất giữa chúng.
Kết quả là, sau pha $n$-th, giá trị $d[i][j]$ trong ma trận khoảng cách là độ dài của đường đi ngắn nhất giữa $i$ và $j$, hoặc là $\infty$ nếu đường đi giữa các đỉnh $i$ và $j$ không tồn tại.

Lưu ý cuối cùng - chúng ta không cần tạo ma trận khoảng cách riêng $d_{\text{new}}[ ][ ]$ để lưu trữ tạm thời các đường đi ngắn nhất của pha $k$-th, tức là mọi thay đổi có thể được thực hiện trực tiếp trong ma trận $d[ ][ ]$ ở bất kỳ pha nào.
Trên thực tế, ở bất kỳ pha $k$-th nào, chúng tôi chỉ cải thiện khoảng cách của bất kỳ đường đi nào trong ma trận khoảng cách, do đó chúng tôi không thể làm xấu đi độ dài của đường đi ngắn nhất đối với bất kỳ cặp đỉnh nào sẽ được xử lý trong pha $(k+1)$-th hoặc muộn hơn.

Độ phức tạp về thời gian của thuật toán này rõ ràng là $O(n^3)$.

## Thực hiện {#implementation}

Giả sử $d[][]$ là một mảng 2D có kích thước $n \times n$, được điền theo pha thứ $0$ như đã giải thích trước đó.
Ngoài ra, chúng tôi sẽ đặt $d[i][i] = 0$ cho bất kỳ $i$ nào ở giai đoạn $0$-th.

Khi đó thuật toán được thực hiện như sau:

```cpp
for (int k = 0; k < n; ++k) {
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            d[i][j] = min(d[i][j], d[i][k] + d[k][j]); 
        }
    }
}
```

Giả sử rằng nếu không có cạnh nào giữa hai đỉnh bất kỳ $i$ và $j$ thì ma trận tại $d[i][j]$ chứa một số lớn (đủ lớn để nó lớn hơn độ dài của bất kỳ đường đi nào trong đồ thị này).
Khi đó, cạnh này sẽ luôn không có lợi để lấy và thuật toán sẽ hoạt động chính xác.

Tuy nhiên, nếu có các cạnh trọng số âm trong đồ thị thì phải thực hiện các biện pháp đặc biệt.
Mặt khác, các giá trị thu được trong ma trận có thể có dạng $\infty - 1$, $\infty - 2$, v.v., tất nhiên, vẫn chỉ ra rằng giữa các đỉnh tương ứng không tồn tại một đường đi.
Do đó, nếu đồ thị có các cạnh trọng số âm thì tốt hơn nên viết thuật toán Floyd-Warshall theo cách sau để nó không thực hiện chuyển đổi bằng các đường dẫn không tồn tại.

```cpp
for (int k = 0; k < n; ++k) {
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            if (d[i][k] < INF && d[k][j] < INF)
                d[i][j] = min(d[i][j], d[i][k] + d[k][j]); 
        }
    }
}
```

## Lấy chuỗi đỉnh theo đường đi ngắn nhất {#retrieving-the-sequence-of-vertices-in-the-shortest-path}

Thật dễ dàng để duy trì thông tin bổ sung mà nhờ đó có thể truy xuất đường đi ngắn nhất giữa hai đỉnh bất kỳ dưới dạng một chuỗi các đỉnh.

Đối với điều này, ngoài ma trận khoảng cách $d[ ][ ]$, phải duy trì ma trận tổ tiên $p[ ][ ]$, ma trận này sẽ chứa số pha trong đó khoảng cách ngắn nhất giữa hai đỉnh được sửa đổi lần cuối.
Rõ ràng là số pha không gì khác hơn là một đỉnh ở giữa đường đi ngắn nhất mong muốn.
Bây giờ chúng ta chỉ cần tìm đường đi ngắn nhất giữa các đỉnh $i$ và $p[i][j]$, và giữa $p[i][j]$ và $j$.
Điều này dẫn đến một thuật toán tái thiết đệ quy đơn giản của đường đi ngắn nhất.

## Trường hợp trọng số có thật {#the-case-of-real-weights}

Nếu trọng số của các cạnh không phải là số nguyên mà là số thực thì cần phải tính đến các lỗi xảy ra khi làm việc với các kiểu float.

Thuật toán Floyd-Warshall có tác dụng khó chịu là các lỗi tích lũy rất nhanh.
Trong thực tế, nếu có lỗi trong giai đoạn đầu tiên của $\delta$, lỗi này có thể lan truyền sang lần lặp thứ hai với tên gọi $2 \delta$, đến lần lặp thứ ba với tên $4 \delta$, v.v.

Để tránh điều này, thuật toán có thể được sửa đổi để tính đến lỗi (EPS = $\delta$) bằng cách sử dụng phép so sánh sau:

```cpp
if (d[i][k] + d[k][j] < d[i][j] - EPS)
    d[i][j] = d[i][k] + d[k][j]; 
```

## Trường hợp chu kỳ âm {#the-case-of-negative-cycles}

Về mặt chính thức, thuật toán Floyd-Warshall không áp dụng cho các đồ thị chứa (các) chu kỳ trọng số âm.
Nhưng đối với tất cả các cặp đỉnh $i$ và $j$ không tồn tại đường đi bắt đầu tại $i$, đi theo chu trình âm và kết thúc tại $j$, thuật toán sẽ vẫn hoạt động chính xác.

Đối với cặp đỉnh không tồn tại câu trả lời (do có chu trình âm trong đường đi giữa chúng), thuật toán Floyd sẽ lưu trữ bất kỳ số nào (có thể rất âm, nhưng không nhất thiết) trong ma trận khoảng cách.
Tuy nhiên, có thể cải thiện thuật toán Floyd-Warshall để nó xử lý cẩn thận các cặp đỉnh như vậy và đưa ra chúng, ví dụ như $-\text{INF}$.

Điều này có thể được thực hiện theo cách sau:
chúng ta hãy chạy thuật toán Floyd-Warshall thông thường cho đồ thị nhất định.
Khi đó, đường đi ngắn nhất giữa các đỉnh $i$ và $j$ không tồn tại, khi và chỉ khi, có một đỉnh $t$ sao cho $t$ có thể truy cập được từ $i$ và $j$ có thể truy cập được từ $t$, với $d[t][t] < 0$.

Ngoài ra, khi sử dụng thuật toán Floyd-Warshall cho các đồ thị với chu kỳ âm, chúng ta nên lưu ý rằng có thể nảy sinh các tình huống trong đó khoảng cách có thể tiến nhanh theo cấp số nhân về phía âm.
Do đó, tràn số nguyên phải được xử lý bằng cách giới hạn khoảng cách tối thiểu bằng một số giá trị (ví dụ: $-\text{INF}$).

Để tìm hiểu thêm về cách tìm chu kỳ âm trong đồ thị, hãy xem bài viết riêng [Tìm chu kỳ âm trong đồ thị](finding-negative-cycle-in-đồ thị.md).

## Vấn đề thực hành {#practice-problems}
 - [UVA: Nhảy trang](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=762)
 - [SPOJ: Những người bạn có thể có](http://www.spoj.com/problems/SOCIALNE/)
 - [CODEFORCES: Greg và đồ thị](http://codeforces.com/problemset/problem/295/B)
 - [SPOJ: CHICAGO - 106 dặm tới Chicago](http://www.spoj.com/problems/CHICAGO/)
 * [UVA 10724 - Xây dựng đường bộ](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=1665)
 * [UVA 117 - Nhân viên bưu điện đổ chuông một lần](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=53)
 * [Codeforces - Du hành đồ thị](http://codeforces.com/problemset/problem/21/D)
 * [UVA - 1198 - Bài toán tập trắc địa](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=3639)
 * [UVA - 10048 - Chứng sợ âm thanh](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=989)
 * [UVA - 125 - Đánh số đường dẫn](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=61)
 * [LOJ - Công ty du lịch](http://lightoj.com/volume_showproblem.php?problem=1221)
 * [UVA 423 - MPI Vòng xoáy](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=364)
 * [UVA 1416 - Chiến tranh và Hậu cần](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=4162)
 * [UVA 1233 - USHER](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=3674)
 * [UVA 10793 - Cuộc tấn công của lũ Orc](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=1734)
 * [UVA 10099 Hướng dẫn du lịch](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=1040)
 * [UVA 869 - So sánh hãng hàng không](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=810)
 * [UVA 13211 - Geonosis](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=5134)
 * [SPOJ - Bảo vệ người Rohan](http://www.spoj.com/problems/ROHAAN/)
 * [Codeforces - Đường ở Berland](http://codeforces.com/contest/25/problem/C)
 * [Codeforces - Vấn đề về chuỗi](http://codeforces.com/contest/33/problem/B)
 * [GYM - Di chuyển hưng phấn (C)](http://codeforces.com/gym/101223)
 * [SPOJ - Kinh doanh chênh lệch giá](http://www.spoj.com/problems/ARBITRAG/)
 * [UVA - 12179 - Vé có giá ngẫu nhiên](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=3331)
 * [LOJ - 1086 - Đường chạy bộ](http://lightoj.com/volume_showproblem.php?problem=1086)
 * [SPOJ - Thành phần](http://www.spoj.com/problems/INGRED/)
 * [CSES - Tuyến đường ngắn nhất II](https://cses.fi/problemset/task/1672)
