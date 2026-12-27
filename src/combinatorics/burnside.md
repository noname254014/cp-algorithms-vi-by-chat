---
tags:
  - Translated
e_maxx_link: burnside_polya
---

# Bổ đề Burnside / định lý đếm Pólya { #burnsides-lemma-polya-enumeration-theorem }

## Bổ đề Burnside { #burnsides-lemma }

**Bổ đề Burnside** được phát biểu và chứng minh bởi **Burnside** năm 1897, nhưng về mặt lịch sử nó đã được **Frobenius** phát hiện năm 1887, và thậm chí sớm hơn vào năm 1845 bởi **Cauchy**.
Do đó nó đôi khi còn được gọi là **bổ đề Cauchy-Frobenius**.

Bổ đề Burnside cho phép ta đếm số lớp tương đương trong các tập hợp, dựa trên tính đối xứng bên trong.

### Đối tượng và biểu diễn { #objects-and-representations }

Ta phải phân biệt rõ giữa số lượng đối tượng và số lượng biểu diễn.

Các biểu diễn khác nhau có thể tương ứng với cùng một đối tượng, nhưng đương nhiên mỗi biểu diễn chỉ tương ứng với đúng một đối tượng.
Do đó tập tất cả các biểu diễn được chia thành các lớp tương đương.
Nhiệm vụ của ta là tính số đối tượng, hay tương đương, số lớp tương đương.
Ví dụ sau sẽ làm rõ hơn sự khác biệt giữa đối tượng và biểu diễn.

### Ví dụ: tô màu cây nhị phân { #example-coloring-of-binary-trees }

Giả sử ta có bài toán sau.
Ta phải đếm số cách tô màu một cây nhị phân có gốc gồm $n$ đỉnh bằng hai màu, trong đó tại mỗi đỉnh ta không phân biệt con trái và con phải.

Ở đây tập đối tượng là tập các cách tô màu khác nhau của cây.

Bây giờ ta định nghĩa tập biểu diễn.
Một biểu diễn của một cách tô màu là một hàm $f(v)$, gán cho mỗi đỉnh một màu (ở đây ta dùng các màu $0$ và $1$).
Tập biểu diễn là tập chứa tất cả các hàm có dạng này, và kích thước của nó hiển nhiên bằng $2^n$.

Đồng thời ta đưa vào một phân hoạch của tập này thành các lớp tương đương.

Ví dụ, giả sử $n = 3$, và cây gồm gốc $1$ cùng hai con $2$ và $3$ của nó.
Khi đó các hàm $f_1$ và $f_2$ sau được coi là tương đương.

$$\begin{array}{ll}
f_1(1) = 0 & f_2(1) = 0\\
f_1(2) = 1 & f_2(2) = 0\\
f_1(3) = 0 & f_2(3) = 1
\end{array}$$

### Hoán vị bất biến { #invariant-permutations }

Vì sao hai hàm $f_1$ và $f_2$ này thuộc cùng một lớp tương đương?
Trực giác thì dễ hiểu — ta có thể hoán đổi các con của đỉnh $1$, tức các đỉnh $2$ và $3$, và sau biến đổi như vậy hàm $f_1$ sẽ trùng với $f_2$.

Nhưng về hình thức điều này nghĩa là tồn tại một **hoán vị bất biến** $\pi$ (tức một hoán vị không làm thay đổi bản thân đối tượng, mà chỉ thay đổi biểu diễn của nó), sao cho:

$$f_2 \pi \equiv f_1$$

Vậy bắt đầu từ định nghĩa đối tượng, ta có thể tìm tất cả các hoán vị bất biến, tức tất cả các hoán vị không làm thay đổi đối tượng khi áp dụng hoán vị đó lên biểu diễn.
Sau đó ta có thể kiểm tra hai hàm $f_1$ và $f_2$ có tương đương không (tức chúng có tương ứng cùng một đối tượng không) bằng cách kiểm tra điều kiện $f_2 \pi \equiv f_1$ với mỗi hoán vị bất biến (hoặc tương đương $f_1 \pi \equiv f_2$).
Nếu tìm được ít nhất một hoán vị thỏa điều kiện, thì $f_1$ và $f_2$ tương đương, ngược lại thì không.

Tìm tất cả các hoán vị bất biến như vậy theo định nghĩa đối tượng là một bước then chốt cho việc áp dụng cả bổ đề Burnside lẫn định lý đếm Pólya.
Rõ ràng các hoán vị bất biến này phụ thuộc vào bài toán cụ thể, và việc tìm chúng là một quá trình thuần túy heuristic dựa trên các cân nhắc trực giác.
Tuy nhiên trong hầu hết các trường hợp, chỉ cần tìm thủ công vài hoán vị "cơ bản", mà từ đó tất cả các hoán vị khác có thể được sinh ra (và phần công việc này có thể giao cho máy tính).

Không khó để hiểu rằng các hoán vị bất biến tạo thành một **nhóm**, vì tích (hợp thành) của các hoán vị bất biến lại là một hoán vị bất biến.
Ta ký hiệu **nhóm các hoán vị bất biến** là $G$.

### Phát biểu bổ đề { #the-statement-of-the-lemma }

Để phát biểu bổ đề, ta cần thêm một định nghĩa từ đại số.
Một **điểm bất động** $f$ đối với hoán vị $\pi$ là một phần tử bất biến dưới hoán vị này: $f \equiv f \pi$.
Ví dụ trong ví dụ của ta, các điểm bất động là những hàm $f$ tương ứng với các cách tô màu không thay đổi khi áp dụng hoán vị $\pi$ (tức chúng không thay đổi theo nghĩa hình thức của đẳng thức hàm).
Ta ký hiệu $I(\pi)$ là **số điểm bất động** của hoán vị $\pi$.

Khi đó **bổ đề Burnside** phát biểu như sau:
số lớp tương đương bằng tổng số điểm bất động đối với tất cả các hoán vị trong nhóm $G$, chia cho kích thước của nhóm này:

$$|\text{Classes}| = \frac{1}{|G|} \sum_{\pi \in G} I(\pi)$$

Mặc dù bản thân bổ đề Burnside không tiện dùng lắm trong thực tế (không rõ làm sao để nhanh chóng tìm giá trị $I(\pi)$), nó thể hiện rõ nhất bản chất toán học mà ý tưởng tính các lớp tương đương dựa trên.

### Chứng minh bổ đề Burnside { #proof-of-burnsides-lemma }

Chứng minh bổ đề Burnside mô tả ở đây không quan trọng cho các ứng dụng thực tế, nên có thể bỏ qua khi đọc lần đầu.

Chứng minh ở đây là chứng minh đơn giản nhất đã biết, và không dùng lý thuyết nhóm.
Chứng minh được công bố bởi Kenneth P. Bogart năm 1991.

Ta cần chứng minh phát biểu sau:

$$|\text{Classes}| \cdot |G| = \sum_{\pi \in G} I(\pi)$$

Giá trị vế phải chẳng qua là số các "cặp bất biến" $(f, \pi)$, tức các cặp sao cho $f \pi \equiv f$.
Rõ ràng ta có thể đổi thứ tự cộng.
Ta để tổng chạy qua tất cả các phần tử $f$ và cộng các giá trị $J(f)$ — số hoán vị mà với chúng $f$ là điểm bất động.

$$|\text{Classes}| \cdot |G| = \sum_{f} J(f)$$

Để chứng minh công thức này, ta sẽ lập một bảng với các cột được ghi nhãn bởi tất cả các hàm $f_i$ và các hàng được ghi nhãn bởi tất cả các hoán vị $\pi_j$.
Và ta điền các ô bằng $f_i \pi_j$.
Nếu ta nhìn các cột trong bảng này như các tập hợp, thì một số cột sẽ trùng nhau, và điều này nghĩa là các hàm $f$ tương ứng với các cột đó cũng tương đương.
Vậy số các cột khác nhau (như các tập hợp) bằng số lớp.
Nhân tiện, từ góc độ lý thuyết nhóm, cột được ghi nhãn bởi $f_i$ là quỹ đạo của phần tử này.
Đối với các phần tử tương đương, các quỹ đạo trùng nhau, và số quỹ đạo cho đúng số lớp.

Như vậy các cột của bảng phân rã thành các lớp tương đương.
Hãy cố định một lớp, và nhìn các cột trong nó.
Thứ nhất, lưu ý rằng các cột này chỉ có thể chứa các phần tử $f_i$ của lớp tương đương (nếu không thì một hoán vị $\pi_j$ nào đó đã chuyển một trong các hàm sang lớp tương đương khác, điều bất khả thi vì ta chỉ nhìn các hoán vị bất biến).
Thứ hai, mỗi phần tử $f_i$ sẽ xuất hiện cùng một số lần trong mỗi cột (điều này cũng suy ra từ việc các cột tương ứng với các phần tử tương đương).
Từ đây ta có thể kết luận rằng tất cả các cột trong cùng một lớp tương đương trùng nhau như các đa tập.

Bây giờ cố định một phần tử $f$ tùy ý.
Một mặt, nó xuất hiện trong cột của nó đúng $J(f)$ lần (theo định nghĩa).
Mặt khác, tất cả các cột trong cùng một lớp tương đương giống nhau như các đa tập.
Do đó trong mỗi cột của một lớp tương đương cho trước, bất kỳ phần tử $g$ nào cũng xuất hiện đúng $J(g)$ lần.

Vậy nếu ta tùy ý lấy một cột từ mỗi lớp tương đương, và cộng số phần tử trong chúng, ta nhận được một mặt là $|\text{Classes}| \cdot |G|$ (đơn giản là nhân số cột với số hàng), mặt khác là tổng các đại lượng $J(f)$ cho tất cả $f$ (điều này suy ra từ tất cả các lập luận trước):

$$|\text{Classes}| \cdot |G| = \sum_{f} J(f)$$

## Định lý đếm Pólya { #polya-enumeration-theorem }

Định lý đếm Pólya là sự tổng quát hóa của bổ đề Burnside, và nó cũng cung cấp một công cụ tiện lợi hơn để tìm số lớp tương đương.
Cần lưu ý rằng định lý này đã được Redfield phát hiện trước Pólya vào năm 1927, nhưng bài công bố của ông không được các nhà toán học chú ý.
Pólya độc lập đạt đến cùng kết quả vào năm 1937, và bài công bố của ông thành công hơn.

Ở đây ta chỉ bàn một trường hợp đặc biệt của định lý đếm Pólya, sẽ rất hữu ích trong thực tế.
Công thức tổng quát của định lý sẽ không được bàn.

Ta ký hiệu $C(\pi)$ là số chu trình trong hoán vị $\pi$.
Khi đó công thức sau (một **trường hợp đặc biệt của định lý đếm Pólya**) đúng:

$$|\text{Classes}| = \frac{1}{|G|} \sum_{\pi \in G} k^{C(\pi)}$$

$k$ là số giá trị mà mỗi phần tử biểu diễn có thể nhận; trong trường hợp tô màu cây nhị phân thì $k = 2$.

### Chứng minh { #evidence }

Công thức này là hệ quả trực tiếp của bổ đề Burnside.
Để có được nó, ta chỉ cần tìm biểu thức tường minh cho $I(\pi)$ xuất hiện trong bổ đề.
Nhớ rằng $I(\pi)$ là số điểm bất động trong hoán vị $\pi$.

Vậy ta xét một hoán vị $\pi$ và một phần tử $f$ nào đó.
Trong quá trình áp dụng $\pi$, các phần tử trong $f$ di chuyển theo các chu trình của hoán vị.
Vì kết quả phải thỏa $f \equiv f \pi$, các phần tử bị một chu trình chạm tới phải bằng nhau.
Đồng thời các chu trình khác nhau là độc lập.
Vậy với mỗi chu trình của hoán vị $\pi$ ta có thể chọn một giá trị (trong $k$ giá trị có thể) và như vậy ta nhận được số điểm bất động:

$$I(\pi) = k^{C(\pi)}$$

## Ứng dụng: Tô màu chuỗi hạt { #application-coloring-necklaces }

Bài toán "Chuỗi hạt" (Necklace) là một trong các bài toán tổ hợp kinh điển.
Nhiệm vụ là đếm số chuỗi hạt khác nhau gồm $n$ hạt, mỗi hạt có thể được sơn một trong $k$ màu.
Khi so sánh hai chuỗi hạt, chúng có thể được xoay, nhưng không được lật ngược (tức cho phép phép dịch vòng).

Trong bài toán này ta có thể tìm ngay nhóm các hoán vị bất biến:

$$\begin{align}
\pi_0 &= 1 2 3 \dots n\\
\pi_1 &= 2 3 \dots n 1\\
\pi_2 &= 3 \dots n 12\\
&\dots\\
\pi_{n-1} &= n 1 2 3\dots\end{align}$$

Hãy tìm công thức tường minh để tính $C(\pi_i)$.
Trước tiên lưu ý rằng hoán vị $\pi_i$ có ở vị trí thứ $j$ giá trị $i + j$ (lấy modulo $n$).
Nếu ta kiểm tra cấu trúc chu trình của $\pi_i$,
ta thấy $1$ đi đến $1 + i$, $1 + i$ đi đến $1 + 2i$, đi đến $1 + 3i$, v.v., cho đến khi đến một số có dạng $1 + k n$.
Các phát biểu tương tự có thể đưa ra cho các phần tử còn lại.
Vậy ta thấy tất cả các chu trình có cùng độ dài, cụ thể là $\frac{\text{lcm}(i, n)}{i} = \frac{n}{\gcd(i, n)}$.
Do đó số chu trình trong $\pi_i$ sẽ bằng $\gcd(i, n)$.

Thay các giá trị này vào định lý đếm Pólya, ta nhận được lời giải:

$$\frac{1}{n} \sum_{i=1}^n k^{\gcd(i, n)}$$

Bạn có thể để công thức ở dạng này, hoặc đơn giản hóa nó hơn nữa.
Hãy chuyển tổng để nó chạy qua tất cả các ước số của $n$.
Trong tổng ban đầu sẽ có nhiều số hạng tương đương: nếu $i$ không phải ước số của $n$, thì một ước số như vậy có thể tìm được sau khi tính $\gcd(i, n)$.
Do đó với mỗi ước số $d ~|~ n$, số hạng $k^{\gcd(d, n)} = k^d$ của nó sẽ xuất hiện trong tổng nhiều lần, tức đáp án của bài toán có thể viết lại là

$$\frac{1}{n} \sum_{d ~|~ n} C_d k^d,$$

trong đó $C_d$ là số các số $i$ sao cho $\gcd(i, n) = d$.
Ta có thể tìm biểu thức tường minh cho giá trị này.
Bất kỳ số $i$ như vậy đều có dạng $i = d j$ với $\gcd(j, n / d) = 1$ (nếu không $\gcd(i, n) > d$).
Vậy ta có thể đếm số các $j$ có tính chất này.
[Hàm phi Euler](../algebra/phi-function.md) cho ta kết quả $C_d = \phi(n / d)$, và do đó ta nhận được đáp án:

$$\frac{1}{n} \sum_{d ~|~ n} \phi\left(\frac{n}{d}\right) k^d$$

## Ứng dụng: Tô màu hình xuyến { #application-coloring-a-torus }

Khá thường xuyên ta không thể có công thức tường minh cho số lớp tương đương.
Trong nhiều bài toán, số hoán vị trong một nhóm có thể quá lớn để tính thủ công và không thể tính giải tích số chu trình trong chúng.

Trong trường hợp đó ta nên tìm thủ công vài hoán vị "cơ bản", sao cho chúng có thể sinh ra toàn bộ nhóm $G$.
Tiếp theo ta có thể viết một chương trình sẽ sinh tất cả các hoán vị của nhóm $G$, đếm số chu trình trong chúng, và tính đáp án bằng công thức.

Xét ví dụ bài toán tô màu hình xuyến.
Có một tờ giấy kẻ ô $n \times m$ ($n < m$), một số ô là đen.
Sau đó một hình trụ thu được từ tờ giấy này bằng cách dán hai cạnh có độ dài $m$ lại với nhau.
Rồi một hình xuyến được tạo từ hình trụ bằng cách dán hai đường tròn (trên và dưới) lại với nhau không xoắn.
Nhiệm vụ là tính số hình xuyến tô màu khác nhau, giả sử ta không nhìn thấy các đường nối, và hình xuyến có thể được xoay.

Ta lại bắt đầu với một tờ giấy $n \times m$.
Dễ thấy rằng các loại biến đổi sau bảo toàn lớp tương đương:
dịch vòng các hàng, dịch vòng các cột, và xoay tờ giấy 180 độ.
Cũng dễ thấy rằng các biến đổi này có thể sinh ra toàn bộ nhóm các biến đổi bất biến.
Nếu ta đánh số các ô của tờ giấy theo cách nào đó, thì ta có thể viết ba hoán vị $p_1$, $p_2$, $p_3$ tương ứng với các loại biến đổi này.

Tiếp theo chỉ còn lại việc sinh tất cả các hoán vị thu được dưới dạng tích.
Rõ ràng tất cả các hoán vị như vậy có dạng $p_1^{i_1} p_2^{i_2} p_3^{i_3}$ với $i_1 = 0 \dots m-1$, $i_2 = 0 \dots n-1$, $i_3 = 0 \dots 1$.

Vậy ta có thể viết các cài đặt cho bài toán này.

```{.cpp file=burnside_tori}
using Permutation = vector<int>;

void operator*=(Permutation& p, Permutation const& q) {
    Permutation copy = p;
    for (int i = 0; i < p.size(); i++)
        p[i] = copy[q[i]];
}

int count_cycles(Permutation p) {
    int cnt = 0;
    for (int i = 0; i < p.size(); i++) {
        if (p[i] != -1) {
            cnt++;
            for (int j = i; p[j] != -1;) {
                int next = p[j];
                p[j] = -1;
                j = next;
            }
        }
    }
    return cnt;
}

int solve(int n, int m) {
    Permutation p(n*m), p1(n*m), p2(n*m), p3(n*m);
    for (int i = 0; i < n*m; i++) {
        p[i] = i;
        p1[i] = (i % n + 1) % n + i / n * n;
        p2[i] = (i / n + 1) % m * n + i % n;
        p3[i] = (m - 1 - i / n) * n + (n - 1 - i % n);
    }

    set<Permutation> s;
    for (int i1 = 0; i1 < n; i1++) {
        for (int i2 = 0; i2 < m; i2++) {
            for (int i3 = 0; i3 < 2; i3++) {
                s.insert(p);
                p *= p3;
            }
            p *= p2;
        }
        p *= p1;
    }

    int sum = 0;
    for (Permutation const& p : s) {
        sum += 1 << count_cycles(p);
    }
    return sum / s.size();
}
```
## Bài tập { #practice-problems }
* [CSES - Counting Necklaces](https://cses.fi/problemset/task/2209)
* [CSES - Counting Grids](https://cses.fi/problemset/task/2210)
* [Codeforces - Buildings](https://codeforces.com/gym/101873/problem/B)
* [CS Academy - Cube Coloring](https://csacademy.com/contest/beta-round-8/task/cube-coloring/)
* [Codeforces - Side Transmutations](https://codeforces.com/contest/1065/problem/E)
* [LightOJ - Necklace](https://vjudge.net/problem/LightOJ-1419)
* [POJ - Necklace of Beads](http://poj.org/problem?id=1286)
* [CodeChef - Lucy and Flowers](https://www.codechef.com/problems/DECORATE)
* [HackerRank - Count the Necklaces](https://www.hackerrank.com/contests/infinitum12/challenges/count-the-necklaces)
* [POJ - Magic Bracelet](http://poj.org/problem?id=2888)
* [SPOJ - Sorting Machine](https://www.spoj.com/problems/SRTMACH/)
* [Project Euler - Pizza Toppings](https://projecteuler.net/problem=281)
* [ICPC 2011 SERCP - Alphabet Soup](https://basecamp.eolymp.com/tr/problems/3064)
* [GCPC 2017 - Buildings](https://basecamp.eolymp.com/en/problems/11615)
