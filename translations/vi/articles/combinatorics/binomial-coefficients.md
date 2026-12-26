---
tags:
  - Translated
e_maxx_link: binomial_coeff
---

> **B?n d?ch:** [B?i g?c](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/combinatorics/binomial-coefficients.md); gi?y ph?p [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Hệ số nhị thức # 
Hệ số nhị thức $\binom n k$ là số cách để chọn một tập hợp các phần tử $k$ từ các phần tử khác nhau của $n$ mà không tính đến thứ tự sắp xếp của các phần tử này (tức là số lượng các tập hợp không có thứ tự).
Hệ số nhị thức cũng là hệ số trong khai triển của $(a + b) ^ n$ (còn gọi là định lý nhị thức):
$$ (a+b)^n = \binom n 0 a^n + \binom n 1 a^{n-1} b + \binom n 2 a^{n-2} b^2 + \cdots + \binom n k a^{n-k} b^k + \cdots + \binom n n b^n $$

Người ta tin rằng công thức này, cũng như tam giác cho phép tính toán hiệu quả các hệ số, đã được Blaise Pascal phát hiện vào thế kỷ 17. Tuy nhiên, điều này đã được nhà toán học Trung Quốc Yang Hui, sống ở thế kỷ 13, biết đến. Có lẽ nó được phát hiện bởi học giả người Ba Tư Omar Khayyam. Hơn nữa, nhà toán học Ấn Độ Pingala, người sống sớm hơn vào thế kỷ thứ 3. BC, có kết quả tương tự. Công lao của Newton là ông đã khái quát được công thức này cho các số mũ không tự nhiên.
## Tính toán
**Công thức phân tích** để tính toán:
$$ \binom n k = \frac {n!} {k!(n-k)!} $$

Công thức này có thể dễ dàng suy ra từ bài toán sắp xếp theo thứ tự (số cách để chọn $k$ các phần tử khác nhau từ $n$ các phần tử khác nhau). Đầu tiên, hãy đếm số lượng lựa chọn được sắp xếp theo thứ tự của các phần tử $k$. Có các cách $n$ để chọn phần tử đầu tiên, các cách $n-1$ để chọn phần tử thứ hai, các cách $n-2$ để chọn phần tử thứ ba, v.v. Kết quả chúng ta thu được công thức tính số cách sắp xếp theo thứ tự: $n (n-1) (n-2) \cdots (n - k + 1) = \frac {n!} {(n-k)!}$. Chúng ta có thể dễ dàng chuyển sang cách sắp xếp không có thứ tự, lưu ý rằng mỗi cách sắp xếp không có thứ tự tương ứng chính xác với các cách sắp xếp có thứ tự $k!$ ($k!$ là số hoán vị có thể có của các phần tử $k$). Chúng ta có được công thức cuối cùng bằng cách chia $\frac {n!} {(n-k)!}$ cho $k!$.
**Công thức tái phát** (gắn liền với "Tam giác Pascal" nổi tiếng):
$$ \binom n k = \binom {n-1} {k-1} + \binom {n-1} k $$

Thật dễ dàng để suy ra điều này bằng cách sử dụng công thức giải tích.
Lưu ý rằng đối với $n \lt k$, giá trị của $\binom n k$ được coi là bằng 0.
Thuộc tính ## 
Hệ số nhị thức có nhiều tính chất khác nhau. Dưới đây là cách đơn giản nhất trong số đó:
*   Quy tắc đối xứng:
    \[ \binom n k = \binom n {n-k} \]

*   Xây dựng trong:
    \[ \binom n k = \frac n k \binom {n-1} {k-1} \]

*   Sum trên $k$:
    \[ \sum_{k = 0}^n \binom n k = 2 ^ n \]

*   Sum trên $n$:
    \[ \sum_{m = 0}^n \binom m k = \binom {n + 1} {k + 1} \]

*   Sum trên $n$ và $k$:
    \[ \sum_{k = 0}^m  \binom {n + k} k = \binom {n + m + 1} m \]

*   Tổng các bình phương:
    \[ {\binom n 0}^2 + {\binom n 1}^2 + \cdots + {\binom n n}^2 = \binom {2n} n \]

*   Tổng trọng số:
    \[ 1 \binom n 1 + 2 \binom n 2 + \cdots + n \binom n n = n 2^{n-1} \]

*   Kết nối với [số Fibonacci](../algebra/fibonacci-numbers.md):
    \[ \binom n 0 + \binom {n-1} 1 + \cdots + \binom {n-k} k + \cdots + \binom 0 n = F_{n+1} \]

## Tính toán
### Tính toán đơn giản bằng công thức giải tích
Công thức đơn giản, đầu tiên rất dễ viết mã, nhưng phương pháp này có thể bị tràn ngay cả đối với các giá trị tương đối nhỏ của $n$ và $k$ (ngay cả khi câu trả lời hoàn toàn phù hợp với một số kiểu dữ liệu, việc tính toán giai thừa trung gian có thể dẫn đến tràn). Do đó, phương pháp này thường chỉ có thể được sử dụng với [số học dài](../algebra/big-integer.md):
```cpp
int C(int n, int k) {
    int res = 1;
    for (int i = n - k + 1; i <= n; ++i)
        res *= i;
    for (int i = 2; i <= k; ++i)
        res /= i;
    return res;
}
```

### Cải thiện việc triển khai
Lưu ý rằng trong cách triển khai ở trên, tử số và mẫu số có cùng số thừa số ($k$), mỗi thừa số lớn hơn hoặc bằng 1. Do đó, chúng ta có thể thay thế phân số của mình bằng tích $k$, mỗi phân số đều có giá trị thực. Tuy nhiên, ở mỗi bước sau khi nhân kết quả hiện tại với mỗi phân số tiếp theo, kết quả sẽ vẫn là số nguyên (điều này tuân theo tính chất của phân tích nhân tử).
Triển khai C++:
```cpp
int C(int n, int k) {
    double res = 1;
    for (int i = 1; i <= k; ++i)
        res = res * (n - k + i) / i;
    return (int)(res + 0.01);
}
```

Ở đây, chúng tôi cẩn thận chuyển số dấu phẩy động thành số nguyên, có tính đến rằng do lỗi tích lũy nên giá trị này có thể nhỏ hơn một chút so với giá trị thực (ví dụ: $2.99999$ thay vì $3$).
Tam giác ### Pascal
Bằng cách sử dụng mối quan hệ truy hồi, chúng ta có thể xây dựng một bảng các hệ số nhị thức (tam giác Pascal) và lấy kết quả từ đó. Ưu điểm của phương pháp này là kết quả trung gian không bao giờ vượt quá đáp án và việc tính toán từng phần tử bảng mới chỉ cần một phép cộng. Lỗ hổng là việc thực thi chậm đối với $n$ và $k$ lớn nếu bạn chỉ cần một giá trị duy nhất chứ không phải toàn bộ bảng (vì để tính $\binom n k$, bạn sẽ cần xây dựng một bảng gồm tất cả $\binom i j, 1 \le i \le n, 1 \le j \le n$, hoặc ít nhất là $1 \le j \le \min (i, 2k)$). Độ phức tạp về thời gian có thể được coi là $\mathcal{O}(n^2)$.
Triển khai C++:
```cpp
const int maxn = ...;
int C[maxn + 1][maxn + 1];
C[0][0] = 1;
for (int n = 1; n <= maxn; ++n) {
    C[n][0] = C[n][n] = 1;
    for (int k = 1; k < n; ++k)
        C[n][k] = C[n - 1][k - 1] + C[n - 1][k];
}
```

Nếu toàn bộ bảng giá trị là không cần thiết thì chỉ cần lưu trữ hai hàng cuối cùng của nó là đủ (hàng $n$-th hiện tại và $n-1$-th trước đó).
### Tính toán trong $O(1)$ {data-toc-label="Tính toán trong O(1)"}
Cuối cùng, trong một số trường hợp, sẽ có lợi nếu tính trước tất cả các giai thừa để tạo ra bất kỳ hệ số nhị thức cần thiết nào chỉ với hai phép chia sau đó. Điều này có thể thuận lợi khi sử dụng [số học dài](../algebra/big-integer.md), khi bộ nhớ không cho phép tính toán trước toàn bộ tam giác Pascal.

## Tính toán hệ số nhị thức modulo $m$ {data-toc-label="Tính toán hệ số nhị thức modulo m"}
Bạn thường gặp phải vấn đề tính hệ số nhị thức modulo một số $m$.
### Hệ số nhị thức cho $n$ nhỏ {data-toc-label="Hệ số nhị thức cho n nhỏ"}
Cách tiếp cận tam giác Pascal đã thảo luận trước đây có thể được sử dụng để tính toán tất cả các giá trị của $\binom{n}{k} \bmod m$ cho $n$ có kích thước nhỏ hợp lý, vì nó đòi hỏi độ phức tạp về thời gian $\mathcal{O}(n^2)$. Cách tiếp cận này có thể xử lý bất kỳ modulo nào vì chỉ sử dụng các phép toán cộng.

### Hệ số nhị thức modulo số nguyên tố lớn
Công thức tính hệ số nhị thức là
$$\binom n k = \frac {n!} {k!(n-k)!},$$

vì vậy nếu chúng ta muốn tính nó theo modulo một số nguyên tố $m > n$, chúng ta sẽ nhận được
$$\binom n k \equiv n! \cdot (k!)^{-1} \cdot ((n-k)!)^{-1} \mod m.$$

Trước tiên, chúng tôi tính toán trước tất cả các giai thừa modulo $m$ lên đến $\text{MAXN}!$ trong thời gian $O(\text{MAXN})$.
```cpp
factorial[0] = 1;
for (int i = 1; i <= MAXN; i++) {
    factorial[i] = factorial[i - 1] * i % m;
}
```

Và sau đó chúng ta có thể tính hệ số nhị thức theo thời gian $O(\log m)$.
```cpp
long long binomial_coefficient(int n, int k) {
    return factorial[n] * inverse(factorial[k] * factorial[n - k] % m) % m;
}
```

Chúng ta thậm chí có thể tính hệ số nhị thức trong thời gian $O(1)$ nếu chúng ta tính trước nghịch đảo của tất cả các giai thừa trong $O(\text{MAXN} \log m)$ bằng phương pháp thông thường để tính nghịch đảo hoặc thậm chí trong thời gian $O(\text{MAXN})$ bằng cách sử dụng đồng dư $(x!)^{-1} \equiv ((x-1)!)^{-1} \cdot x^{-1}$ và phương thức [tính toán tất cả các nghịch đảo](../algebra/module-inverse.md#mod-inv-all-num) trong $O(n)$.
```cpp
long long binomial_coefficient(int n, int k) {
    return factorial[n] * inverse_factorial[k] % m * inverse_factorial[n - k] % m;
}
```

### Hệ số nhị thức modulo lũy thừa nguyên tố { #mod-prime-pow}
Ở đây chúng tôi muốn tính hệ số nhị thức modulo một số lũy thừa nguyên tố, tức là $m = p^b$ cho một số $p$ nguyên tố.
Nếu $p > \max(k, n-k)$ thì chúng ta có thể sử dụng phương pháp tương tự như được mô tả trong phần trước.
Nhưng nếu $p \le \max(k, n-k)$ thì ít nhất một trong số $k!$ và $(n-k)!$ không nguyên tố cùng nhau với $m$, và do đó chúng ta không thể tính nghịch đảo - chúng không tồn tại.
Tuy nhiên chúng ta có thể tính hệ số nhị thức.
Ý tưởng là như sau:
Chúng tôi tính toán cho mỗi $x!$ số mũ lớn nhất $c$ sao cho $p^c$ chia $x!$, tức là $p^c ~|~ x!$.
Gọi $c(x)$ là con số đó.
Và hãy để $g(x) := \frac{x!}{p^{c(x)}}$.
Khi đó chúng ta có thể viết hệ số nhị thức là:
$$\binom n k = \frac {g(n) p^{c(n)}} {g(k) p^{c(k)} g(n-k) p^{c(n-k)}} = \frac {g(n)} {g(k) g(n-k)}p^{c(n) - c(k) - c(n-k)}$$

Điều thú vị là $g(x)$ hiện không có ước số nguyên tố $p$.
Do đó $g(x)$ nguyên tố cùng nhau với m và chúng ta có thể tính nghịch đảo mô đun của $g(k)$ và $g(n-k)$.
Sau khi tính toán trước tất cả các giá trị cho $g$ và $c$, việc này có thể được thực hiện một cách hiệu quả bằng cách sử dụng lập trình động trong $\mathcal{O}(n)$, chúng ta có thể tính hệ số nhị thức trong thời gian $O(\log m)$.
Hoặc tính toán trước tất cả nghịch đảo và lũy thừa của $p$, sau đó tính hệ số nhị thức trong $O(1)$.
Lưu ý, nếu $c(n) - c(k) - c(n-k) \ge b$ thì hơn $p^b ~|~ p^{c(n) - c(k) - c(n-k)}$ và hệ số nhị thức là $0$.
### Hệ số nhị thức modulo một số tùy ý
Bây giờ chúng ta tính hệ số nhị thức modulo một số mô đun tùy ý $m$.
Gọi hệ số nguyên tố của $m$ là $m = p_1^{e_1} p_2^{e_2} \cdots p_h^{e_h}$.
Chúng ta có thể tính hệ số nhị thức modulo $p_i^{e_i}$ cho mọi $i$.
Điều này mang lại cho chúng ta $h$ các đồng dư khác nhau.
Vì tất cả các moduli $p_i^{e_i}$ đều nguyên tố cùng nhau, nên chúng ta có thể áp dụng [Định lý số dư Trung Hoa](../algebra/chinese-remainder-theorem.md) để tính hệ số nhị thức modulo tích của các moduli, là hệ số nhị thức mong muốn modulo $m$.
### Hệ số nhị thức cho $n$ lớn và modulo nhỏ {data-toc-label="Hệ số nhị thức cho modulo n lớn và modulo nhỏ"}
Khi $n$ quá lớn, thuật toán $\mathcal{O}(n)$ được thảo luận ở trên trở nên không thực tế. Tuy nhiên, nếu modulo $m$ nhỏ thì vẫn có cách tính $\binom{n}{k} \bmod m$.
Khi modulo $m$ là số nguyên tố, có 2 lựa chọn:
* [định lý Lucas](https://en.wikipedia.org/wiki/Lucas's_theorem) có thể được áp dụng để phá vỡ bài toán tính toán $\binom{n}{k} \bmod m$ thành bài toán $\log_m n$ có dạng $\binom{x_i}{y_i} \bmod m$ trong đó $x_i, y_i < m$.  Nếu mỗi hệ số rút gọn được tính toán bằng cách sử dụng các giai thừa được tính toán trước và các giai thừa nghịch đảo thì độ phức tạp là $\mathcal{O}(m + \log_m n)$.
* Có thể sử dụng phương pháp tính toán [giai thừa modulo P](../algebra/factorial-modulo.md) để lấy các giá trị $g$ và $c$ cần thiết và sử dụng chúng như được mô tả trong phần [công suất nguyên tố modulo](#mod-prime-pow). Việc này cần đến $\mathcal{O}(m \log_m n)$.
Khi $m$ không phải là số nguyên tố mà là không có hình vuông, có thể thu được các thừa số nguyên tố của $m$ và hệ số modulo của mỗi thừa số nguyên tố có thể được tính bằng một trong các phương pháp trên và câu trả lời tổng thể có thể thu được bằng Định lý số dư Trung Hoa.
Khi $m$ không vuông góc, [tổng quát hóa định lý Lucas cho lũy thừa nguyên tố](https://web.archive.org/web/20170202003812/http://www.dms.umontreal.ca/~andrew/PDF/BinCoeff.pdf) có thể được áp dụng thay cho định lý Lucas.

## Bài tập thực hành
* [Codechef - Số cách](https://www.codechef.com/LTIME24/problems/NWAYS/)
* [Codeforces - Curious Array](http://codeforces.com/problemset/problem/407/C)
* [LightOj - Dây chuyền](http://www.lightoj.com/volume_showproblem.php?problem=1419)
* [HACKEREARTH: Hệ số nhị thức](https://www.hackerearth.com/problem/algorithm/binomial-coefficient-1/description/)
* [SPOJ - Ada và các nhóm](http://www.spoj.com/problems/ADATEAMS/)
* [SPOJ - Đi bộ tham lam](http://www.spoj.com/problems/UCV2013E/)
* [UVa 13214 - Lưới của Robot](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=5137)
* [SPOJ - Dự đoán tốt](http://www.spoj.com/problems/GOODB/)
* [SPOJ - Trò chơi bài](http://www.spoj.com/problems/HC12/)
* [SPOJ - Topper Rama Rao](http://www.spoj.com/problems/HLP_RAMS/)
* [UVa 13184 - Đếm các cạnh và đồ thị](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=5095)
* [Codeforces - Anton và Trường học 2](http://codeforces.com/contest/785/problem/D)
* [Codeforces - Vi khuẩn cận chiến](http://codeforces.com/contest/760/problem/F)
* [Codeforces - Điểm, Dòng và Tiêu đề làm sẵn](http://codeforces.com/contest/872/problem/E)
* [SPOJ - Câu đố tối thượng](https://www.spoj.com/problems/DCEPC13D/)
* [CodeChef - Bánh Sandwich Dài](https://www.codechef.com/MAY17/problems/SANDWICH/)
* [Codeforces - Đặt Jinas](https://codeforces.com/problemset/problem/1696/E)
## Tham khảo
* [Blog cái.devtail.io](https://fishi.devtail.io/weblog/2015/06/25/computing-large-binomial-coefficients-modulo-prime-non-prime/)
* [Câu hỏi về Toán học StackExchange](https://math.stackexchange.com/questions/95491/n-choose-k-bmod-m-using-chinese-remainder-theorem)
* [Câu hỏi thảo luận về CodeChef](https://discuss.codechef.com/questions/98129/your-approach-to-solve-sandwich)