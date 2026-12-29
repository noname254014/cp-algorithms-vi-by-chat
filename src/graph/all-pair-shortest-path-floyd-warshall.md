---
tags:
  - Translated
e_maxx_link: floyd_warshall_algorithm
---

# Floyd-Warshall - tìm mọi đường đi ngắn nhất { #floyd-warshall-algorithm }

Cho một đồ thị có trọng số $G$ có hướng hoặc vô hướng với $n$ đỉnh.
Nhiệm vụ là tìm độ dài đường đi ngắn nhất $d_{ij}$ giữa mỗi cặp đỉnh $i$ và $j$.

Đồ thị có thể có cạnh trọng số âm, nhưng không có chu trình trọng số âm.

Nếu tồn tại một chu trình trọng số âm như vậy, ta có thể cứ đi vòng chu trình đó mãi, mỗi vòng làm chi phí đường đi nhỏ đi.
Như vậy ta có thể làm cho một số đường đi nhỏ tùy ý, hay nói cách khác, đường đi ngắn nhất trở nên không xác định.
Điều đó tự động có nghĩa là một đồ thị vô hướng không thể có cạnh trọng số âm nào, vì một cạnh như vậy đã tạo thành một chu trình trọng số âm, do ta có thể đi qua đi lại dọc cạnh đó bao lâu tùy thích.

Thuật toán này cũng có thể dùng để phát hiện sự tồn tại của chu trình trọng số âm.
Đồ thị có chu trình trọng số âm nếu sau khi thuật toán kết thúc, khoảng cách từ một đỉnh $v$ đến chính nó là âm.

Thuật toán này được công bố đồng thời trong các bài viết của Robert Floyd và Stephen Warshall vào năm 1962.
Tuy nhiên, năm 1959, Bernard Roy đã công bố về cơ bản cùng thuật toán này, nhưng bài công bố của ông không được chú ý.

## Mô tả thuật toán { #description-of-the-algorithm }

Ý tưởng chính của thuật toán là chia quá trình tìm đường đi ngắn nhất giữa hai đỉnh bất kỳ thành nhiều pha tăng dần.

Ta đánh số các đỉnh từ 1 đến $n$.
Ma trận khoảng cách là $d[ ][ ]$.

Trước pha thứ $k$ ($k = 1 \dots n$), $d[i][j]$ với mọi đỉnh $i$ và $j$ lưu độ dài đường đi ngắn nhất giữa đỉnh $i$ và đỉnh $j$, trong đó đường đi chỉ chứa các đỉnh $\{1, 2, ..., k-1\}$ làm đỉnh trung gian.

Nói cách khác, trước pha thứ $k$ giá trị $d[i][j]$ bằng độ dài đường đi ngắn nhất từ đỉnh $i$ đến đỉnh $j$, nếu đường đi này chỉ được phép đi qua các đỉnh có số nhỏ hơn $k$ (đầu và cuối đường đi không bị ràng buộc bởi tính chất này).

Dễ thấy tính chất này đúng với pha đầu tiên. Với $k = 0$, ta có thể điền ma trận với $d[i][j] = w_{i j}$ nếu tồn tại cạnh giữa $i$ và $j$ với trọng số $w_{i j}$, và $d[i][j] = \infty$ nếu không tồn tại cạnh.
Trong thực tế $\infty$ sẽ là một giá trị lớn nào đó.
Như ta sẽ thấy sau, đây là một yêu cầu của thuật toán.

Giả sử bây giờ ta đang ở pha thứ $k$, và muốn tính ma trận $d[ ][ ]$ sao cho nó thỏa yêu cầu của pha thứ $(k + 1)$.
Ta phải cập nhật khoảng cách cho một số cặp đỉnh $(i, j)$.
Có hai trường hợp khác nhau về cơ bản:

*   Đường đi ngắn nhất từ đỉnh $i$ đến đỉnh $j$ với các đỉnh trung gian thuộc tập $\{1, 2, \dots, k\}$ trùng với đường đi ngắn nhất có các đỉnh trung gian thuộc tập $\{1, 2, \dots, k-1\}$.

    Trong trường hợp này, $d[i][j]$ sẽ không đổi trong quá trình chuyển pha.

*   Đường đi ngắn nhất với các đỉnh trung gian thuộc $\{1, 2, \dots, k\}$ ngắn hơn.

    Điều này nghĩa là đường đi ngắn mới đi qua đỉnh $k$.
    Ta có thể tách đường đi ngắn nhất giữa $i$ và $j$ thành hai đường đi:
    đường đi giữa $i$ và $k$, và đường đi giữa $k$ và $j$.
    Rõ ràng cả hai đường đi này chỉ dùng các đỉnh trung gian thuộc $\{1, 2, \dots, k-1\}$ và là các đường đi ngắn nhất theo nghĩa đó.
    Do đó ta đã tính độ dài của các đường đi đó từ trước, và có thể tính độ dài đường đi ngắn nhất giữa $i$ và $j$ là $d[i][k] + d[k][j]$.

Kết hợp hai trường hợp này, ta thấy rằng ta có thể tính lại độ dài của mọi cặp $(i, j)$ trong pha thứ $k$ theo cách sau:

$$d_{\text{mới}}[i][j] = min(d[i][j], d[i][k] + d[k][j])$$

Như vậy, mọi công việc cần thiết trong pha thứ $k$ là duyệt qua tất cả các cặp đỉnh và tính lại độ dài đường đi ngắn nhất giữa chúng.
Kết quả là, sau pha thứ $n$, giá trị $d[i][j]$ trong ma trận khoảng cách là độ dài đường đi ngắn nhất giữa $i$ và $j$, hoặc là $\infty$ nếu đường đi giữa hai đỉnh $i$ và $j$ không tồn tại.

Một nhận xét cuối - ta không cần tạo một ma trận khoảng cách riêng $d_{\text{new}}[ ][ ]$ để tạm thời lưu các đường đi ngắn nhất của pha thứ $k$, tức là mọi thay đổi có thể được thực hiện trực tiếp trong ma trận $d[ ][ ]$ ở bất kỳ pha nào.
Thực ra ở bất kỳ pha thứ $k$ nào ta nhiều nhất chỉ cải thiện khoảng cách của một đường đi trong ma trận, do đó ta không thể làm xấu đi độ dài đường đi ngắn nhất của bất kỳ cặp đỉnh nào sẽ được xử lý ở pha thứ $(k+1)$ hoặc sau đó.

Độ phức tạp thời gian của thuật toán này rõ ràng là $O(n^3)$.

## Cài đặt { #implementation }

Cho $d[][]$ là một mảng 2 chiều kích thước $n \times n$, được điền theo pha thứ $0$ như đã giải thích ở trên.
Đồng thời ta sẽ đặt $d[i][i] = 0$ với mọi $i$ ở pha thứ $0$.

Khi đó thuật toán được cài đặt như sau:

```cpp
for (int k = 0; k < n; ++k) {
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            d[i][j] = min(d[i][j], d[i][k] + d[k][j]); 
        }
    }
}
```

Ta giả sử rằng nếu không có cạnh giữa hai đỉnh $i$ và $j$ bất kỳ, thì ma trận tại $d[i][j]$ chứa một số lớn (đủ lớn sao cho nó lớn hơn độ dài của bất kỳ đường đi nào trong đồ thị này).
Khi đó cạnh đó sẽ luôn không có lợi để đi, và thuật toán sẽ hoạt động đúng.

Tuy nhiên nếu đồ thị có cạnh trọng số âm, phải thực hiện các biện pháp đặc biệt.
Nếu không, các giá trị thu được trong ma trận có thể có dạng $\infty - 1$, $\infty - 2$, v.v., vốn đương nhiên vẫn cho biết giữa các đỉnh tương ứng không tồn tại đường đi.
Do đó, nếu đồ thị có cạnh trọng số âm, tốt hơn là viết thuật toán Floyd-Warshall theo cách sau, để nó không thực hiện các bước chuyển dùng những đường đi không tồn tại.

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

## Truy xuất dãy đỉnh trong đường đi ngắn nhất { #retrieving-the-sequence-of-vertices-in-the-shortest-path }

Dễ dàng duy trì thêm thông tin để có thể truy xuất đường đi ngắn nhất giữa hai đỉnh cho trước dưới dạng một dãy đỉnh.

Để làm việc này, ngoài ma trận khoảng cách $d[ ][ ]$, ta phải duy trì một ma trận tổ tiên $p[ ][ ]$, trong đó sẽ chứa số của pha mà khoảng cách ngắn nhất giữa hai đỉnh được sửa đổi lần cuối.
Rõ ràng số của pha chẳng qua là một đỉnh nằm ở giữa đường đi ngắn nhất cần tìm.
Bây giờ ta chỉ cần tìm đường đi ngắn nhất giữa các đỉnh $i$ và $p[i][j]$, và giữa $p[i][j]$ và $j$.
Điều này dẫn đến một thuật toán truy vết đệ quy đơn giản để khôi phục đường đi ngắn nhất.

## Trường hợp trọng số thực { #the-case-of-real-weights }

Nếu trọng số các cạnh không phải số nguyên mà là số thực, cần tính đến các sai số phát sinh khi làm việc với kiểu số thực dấu phẩy động.

Thuật toán Floyd-Warshall có tác dụng phụ khó chịu là các sai số tích lũy rất nhanh.
Thực ra nếu có sai số $\delta$ ở pha đầu tiên, sai số này có thể lan sang vòng lặp thứ hai thành $2 \delta$, sang vòng lặp thứ ba thành $4 \delta$, v.v.

Để tránh điều này, thuật toán có thể được sửa đổi để tính đến sai số (EPS = $\delta$) bằng cách dùng phép so sánh sau:

```cpp
if (d[i][k] + d[k][j] < d[i][j] - EPS)
    d[i][j] = d[i][k] + d[k][j]; 
```

## Trường hợp có chu trình âm { #the-case-of-negative-cycles }

Về hình thức thuật toán Floyd-Warshall không áp dụng cho đồ thị chứa chu trình trọng số âm.
Nhưng với mọi cặp đỉnh $i$ và $j$ mà không tồn tại đường đi bắt đầu tại $i$, đi qua một chu trình âm, rồi kết thúc tại $j$, thuật toán vẫn sẽ hoạt động đúng.

Với cặp đỉnh mà đáp án không tồn tại (do có chu trình âm trong đường đi giữa chúng), thuật toán Floyd sẽ lưu một số bất kỳ (có thể rất âm, nhưng không nhất thiết) trong ma trận khoảng cách.
Tuy nhiên có thể cải tiến thuật toán Floyd-Warshall, sao cho nó xử lý cẩn thận các cặp đỉnh như vậy, và xuất chúng ra, ví dụ dưới dạng $-\text{INF}$.

Có thể làm điều này theo cách sau:
hãy chạy thuật toán Floyd-Warshall thông thường cho đồ thị cho trước.
Khi đó đường đi ngắn nhất giữa các đỉnh $i$ và $j$ không tồn tại, nếu và chỉ nếu, tồn tại một đỉnh $t$ sao cho, $t$ đến được từ $i$ và $j$ đến được từ $t$, mà $d[t][t] < 0$.

Ngoài ra, khi dùng thuật toán Floyd-Warshall cho đồ thị có chu trình âm, ta cần lưu ý rằng có thể xảy ra tình huống các khoảng cách trở nên âm với tốc độ hàm mũ.
Do đó phải xử lý tràn số nguyên bằng cách giới hạn khoảng cách nhỏ nhất bởi một giá trị nào đó (ví dụ $-\text{INF}$).

Để tìm hiểu thêm về tìm chu trình âm trong đồ thị, xem bài riêng [Tìm chu trình âm trong đồ thị](finding-negative-cycle-in-graph.md).

## Bài tập { #practice-problems }
 - [UVA: Page Hopping](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=762)
 - [SPOJ: Possible Friends](http://www.spoj.com/problems/SOCIALNE/)
 - [CODEFORCES: Greg and Graph](http://codeforces.com/problemset/problem/295/B)
 - [SPOJ: CHICAGO - 106 miles to Chicago](http://www.spoj.com/problems/CHICAGO/)
 * [UVA 10724 - Road Construction](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=1665)
 * [UVA  117 - The Postal Worker Rings Once](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=53)
 * [Codeforces - Traveling Graph](http://codeforces.com/problemset/problem/21/D)
 * [UVA - 1198 - The Geodetic Set Problem](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=3639)
 * [UVA - 10048 - Audiophobia](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=989)
 * [UVA - 125 - Numbering Paths](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=61)
 * [LOJ - Travel Company](http://lightoj.com/volume_showproblem.php?problem=1221)
 * [UVA 423 - MPI Maelstrom](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=364)
 * [UVA 1416 - Warfare And Logistics](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=4162)
 * [UVA 1233 - USHER](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=3674)
 * [UVA 10793 - The Orc Attack](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=1734)
 * [UVA 10099 The Tourist Guide](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=1040)
 * [UVA 869 - Airline Comparison](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=810)
 * [UVA 13211 - Geonosis](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=5134)
 * [SPOJ - Defend the Rohan](http://www.spoj.com/problems/ROHAAN/)
 * [Codeforces - Roads in Berland](http://codeforces.com/contest/25/problem/C)
 * [Codeforces - String Problem](http://codeforces.com/contest/33/problem/B)
 * [GYM - Manic Moving (C)](http://codeforces.com/gym/101223)
 * [SPOJ - Arbitrage](http://www.spoj.com/problems/ARBITRAG/)
 * [UVA - 12179 - Randomly-priced Tickets](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=3331)
 * [LOJ - 1086 - Jogging Trails](http://lightoj.com/volume_showproblem.php?problem=1086)
 * [SPOJ - Ingredients](http://www.spoj.com/problems/INGRED/)
 * [CSES - Shortest Routes II](https://cses.fi/problemset/task/1672)
