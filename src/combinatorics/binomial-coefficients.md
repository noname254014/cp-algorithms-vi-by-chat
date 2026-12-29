---
tags:
  - Translated
e_maxx_link: binomial_coeff
---

# Hệ số nhị thức { #binomial-coefficients }

Hệ số nhị thức $\binom n k$ là số cách chọn một tập gồm $k$ phần tử từ $n$ phần tử khác nhau mà không tính đến thứ tự sắp xếp của các phần tử đó (tức là số tập không có thứ tự).

Hệ số nhị thức cũng là các hệ số trong khai triển của $(a + b) ^ n$ (gọi là định lý nhị thức):

$$ (a+b)^n = \binom n 0 a^n + \binom n 1 a^{n-1} b + \binom n 2 a^{n-2} b^2 + \cdots + \binom n k a^{n-k} b^k + \cdots + \binom n n b^n $$

Người ta cho rằng công thức này, cũng như tam giác cho phép tính các hệ số một cách hiệu quả, do Blaise Pascal phát hiện vào thế kỷ 17. Tuy nhiên, nhà toán học Trung Quốc Dương Huy (Yang Hui), sống ở thế kỷ 13, đã biết đến nó. Có lẽ nó được học giả Ba Tư Omar Khayyam phát hiện. Hơn nữa, nhà toán học Ấn Độ Pingala, sống sớm hơn, vào thế kỷ 3 trước Công nguyên, cũng thu được những kết quả tương tự. Công lao của Newton là đã tổng quát hóa công thức này cho các số mũ không phải số tự nhiên.

## Cách tính { #calculation }

**Công thức giải tích** để tính:

$$ \binom n k = \frac {n!} {k!(n-k)!} $$

Công thức này dễ dàng suy ra từ bài toán chỉnh hợp (số cách chọn $k$ phần tử khác nhau từ $n$ phần tử khác nhau có tính thứ tự). Trước tiên, ta đếm số cách chọn có thứ tự $k$ phần tử. Có $n$ cách chọn phần tử thứ nhất, $n-1$ cách chọn phần tử thứ hai, $n-2$ cách chọn phần tử thứ ba, và cứ thế tiếp tục. Kết quả là ta được công thức tính số chỉnh hợp: $n (n-1) (n-2) \cdots (n - k + 1) = \frac {n!} {(n-k)!}$. Ta dễ dàng chuyển sang các cách chọn không thứ tự nhờ nhận xét rằng mỗi cách chọn không thứ tự tương ứng với đúng $k!$ cách chọn có thứ tự ($k!$ là số hoán vị có thể có của $k$ phần tử). Chia $\frac {n!} {(n-k)!}$ cho $k!$, ta được công thức cuối cùng.

**Công thức truy hồi** (gắn liền với "Tam giác Pascal" nổi tiếng):

$$ \binom n k = \binom {n-1} {k-1} + \binom {n-1} k $$

Có thể dễ dàng suy ra công thức này từ công thức giải tích.

Lưu ý rằng với $n \lt k$, giá trị của $\binom n k$ được coi là bằng 0.

## Tính chất { #properties }

Hệ số nhị thức có rất nhiều tính chất khác nhau. Dưới đây là những tính chất đơn giản nhất:

*   Tính đối xứng:

    \[ \binom n k = \binom n {n-k} \]

*   Rút thừa số:

    \[ \binom n k = \frac n k \binom {n-1} {k-1} \]

*   Tổng theo $k$:

    \[ \sum_{k = 0}^n \binom n k = 2 ^ n \]

*   Tổng theo $n$:

    \[ \sum_{m = 0}^n \binom m k = \binom {n + 1} {k + 1} \]

*   Tổng theo $n$ và $k$:

    \[ \sum_{k = 0}^m  \binom {n + k} k = \binom {n + m + 1} m \]

*   Tổng các bình phương:

    \[ {\binom n 0}^2 + {\binom n 1}^2 + \cdots + {\binom n n}^2 = \binom {2n} n \]

*   Tổng có trọng số:

    \[ 1 \binom n 1 + 2 \binom n 2 + \cdots + n \binom n n = n 2^{n-1} \]

*   Liên hệ với [số Fibonacci](../algebra/fibonacci-numbers.md):

    \[ \binom n 0 + \binom {n-1} 1 + \cdots + \binom {n-k} k + \cdots + \binom 0 n = F_{n+1} \]

## Cách tính { #calculation_1 }

### Tính trực tiếp bằng công thức giải tích { #straightforward-calculation-using-analytical-formula }

Công thức đầu tiên (công thức trực tiếp) rất dễ cài đặt, nhưng cách này dễ bị tràn số ngay cả với $n$ và $k$ tương đối nhỏ (dù đáp số hoàn toàn nằm gọn trong một kiểu dữ liệu nào đó, việc tính các giai thừa trung gian vẫn có thể gây tràn số). Vì vậy, cách này thường chỉ dùng được với [số lớn](../algebra/big-integer.md):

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

### Cài đặt cải tiến { #improved-implementation }

Lưu ý rằng trong cài đặt trên, tử số và mẫu số có cùng số thừa số ($k$), mỗi thừa số đều lớn hơn hoặc bằng 1. Vì vậy, ta có thể thay phân số đó bằng tích của $k$ phân số, mỗi phân số nhận giá trị thực. Tuy nhiên, ở mỗi bước, sau khi nhân đáp số hiện tại với phân số tiếp theo, đáp số vẫn là số nguyên (điều này suy ra từ tính chất rút thừa số).

Cài đặt C++:

```cpp
int C(int n, int k) {
    double res = 1;
    for (int i = 1; i <= k; ++i)
        res = res * (n - k + i) / i;
    return (int)(res + 0.01);
}
```

Ở đây ta cẩn thận ép số dấu phẩy động về số nguyên, vì do sai số tích lũy, giá trị của nó có thể hơi nhỏ hơn giá trị đúng (ví dụ $2.99999$ thay vì $3$).

### Tam giác Pascal { #pascals-triangle }

Dùng hệ thức truy hồi, ta có thể dựng một bảng các hệ số nhị thức (tam giác Pascal) rồi lấy kết quả từ đó. Ưu điểm của cách này là các kết quả trung gian không bao giờ vượt quá đáp số, và việc tính mỗi phần tử mới của bảng chỉ cần một phép cộng. Nhược điểm là chạy chậm với $n$ và $k$ lớn nếu ta chỉ cần một giá trị chứ không cần cả bảng (vì để tính $\binom n k$, ta sẽ phải dựng bảng gồm mọi $\binom i j, 1 \le i \le n, 1 \le j \le n$, hoặc ít nhất là đến $1 \le j \le \min (i, 2k)$). Có thể coi độ phức tạp thời gian là $\mathcal{O}(n^2)$.

<!-- vi:them -->
> **Ghi chú của người dịch:** Thực ra chỉ cần $j \le \min(i, k)$, không cần đến $2k$, vì $\binom i j$ chỉ phụ thuộc vào $\binom {i-1} {j-1}$ và $\binom {i-1} j$.
<!-- /vi:them -->

Cài đặt C++:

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

Nếu không cần toàn bộ bảng giá trị thì chỉ cần lưu hai hàng cuối của bảng (hàng thứ $n$ hiện tại và hàng thứ $n-1$ trước đó) là đủ.

### Tính trong $O(1)$ { #calculation-in-o1 data-toc-label="Tính trong O(1)" }

Cuối cùng, trong một số tình huống, tính trước mọi giai thừa lại có lợi, vì sau đó ta tính được bất kỳ hệ số nhị thức cần thiết nào chỉ bằng hai phép chia. Điều này có thể có lợi khi dùng [số lớn](../algebra/big-integer.md), lúc bộ nhớ không cho phép tính trước toàn bộ tam giác Pascal.


## Tính hệ số nhị thức theo modulo $m$ { #computing-binomial-coefficients-modulo-m data-toc-label="Tính hệ số nhị thức theo modulo m" }

Ta khá thường gặp bài toán tính hệ số nhị thức theo một modulo $m$ nào đó.

### Hệ số nhị thức với $n$ nhỏ { #binomial-coefficient-for-small-n data-toc-label="Hệ số nhị thức với n nhỏ" }

Có thể dùng cách tiếp cận tam giác Pascal đã bàn ở trên để tính mọi giá trị $\binom{n}{k} \bmod m$ với $n$ đủ nhỏ, vì nó đòi hỏi độ phức tạp thời gian $\mathcal{O}(n^2)$. Cách này xử lý được modulo bất kỳ, vì chỉ dùng phép cộng.


### Hệ số nhị thức theo modulo nguyên tố lớn { #binomial-coefficient-modulo-large-prime }

Công thức tính hệ số nhị thức là

$$\binom n k = \frac {n!} {k!(n-k)!},$$

nên nếu muốn tính nó theo modulo một số nguyên tố $m > n$, ta được

$$\binom n k \equiv n! \cdot (k!)^{-1} \cdot ((n-k)!)^{-1} \mod m.$$

Trước tiên, ta tính trước mọi giai thừa modulo $m$ cho đến $\text{MAXN}!$ trong thời gian $O(\text{MAXN})$.

```cpp
factorial[0] = 1;
for (int i = 1; i <= MAXN; i++) {
    factorial[i] = factorial[i - 1] * i % m;
}
```

Sau đó, ta có thể tính hệ số nhị thức trong thời gian $O(\log m)$.

```cpp
long long binomial_coefficient(int n, int k) {
    return factorial[n] * inverse(factorial[k] * factorial[n - k] % m) % m;
}
```

Ta thậm chí có thể tính hệ số nhị thức trong thời gian $O(1)$ nếu tính trước nghịch đảo của mọi giai thừa trong $O(\text{MAXN} \log m)$ bằng phương pháp tính nghịch đảo thông thường, hoặc thậm chí trong $O(\text{MAXN})$ nhờ đồng dư thức $(x!)^{-1} \equiv ((x-1)!)^{-1} \cdot x^{-1}$ và phương pháp [tính mọi nghịch đảo](../algebra/module-inverse.md#mod-inv-all-num) trong $O(n)$.

```cpp
long long binomial_coefficient(int n, int k) {
    return factorial[n] * inverse_factorial[k] % m * inverse_factorial[n - k] % m;
}
```

### Hệ số nhị thức theo modulo lũy thừa nguyên tố  { #mod-prime-pow}

Ở đây ta muốn tính hệ số nhị thức theo modulo một lũy thừa nguyên tố, tức là $m = p^b$ với $p$ nguyên tố nào đó.
Nếu $p > \max(k, n-k)$ thì có thể dùng đúng phương pháp đã mô tả ở mục trước.
Nhưng nếu $p \le \max(k, n-k)$ thì ít nhất một trong hai số $k!$ và $(n-k)!$ không nguyên tố cùng nhau với $m$, do đó ta không tính được nghịch đảo, vì chúng không tồn tại.
Tuy vậy, ta vẫn tính được hệ số nhị thức.

Ý tưởng như sau:
Với mỗi $x!$, ta tính số mũ $c$ lớn nhất sao cho $p^c$ là ước của $x!$, tức là $p^c ~|~ x!$.
Gọi $c(x)$ là số đó.
Và đặt $g(x) := \frac{x!}{p^{c(x)}}$.
Khi đó, ta viết được hệ số nhị thức dưới dạng:

$$\binom n k = \frac {g(n) p^{c(n)}} {g(k) p^{c(k)} g(n-k) p^{c(n-k)}} = \frac {g(n)} {g(k) g(n-k)}p^{c(n) - c(k) - c(n-k)}$$

Điều thú vị là $g(x)$ giờ không còn ước nguyên tố $p$.
Do đó $g(x)$ nguyên tố cùng nhau với m, và ta tính được nghịch đảo modulo của $g(k)$ và $g(n-k)$.

Sau khi tính trước mọi giá trị của $g$ và $c$ (có thể làm hiệu quả bằng quy hoạch động trong $\mathcal{O}(n)$), ta tính được hệ số nhị thức trong thời gian $O(\log m)$.
Hoặc tính trước mọi nghịch đảo và mọi lũy thừa của $p$, rồi tính hệ số nhị thức trong $O(1)$.

Lưu ý, nếu $c(n) - c(k) - c(n-k) \ge b$ thì $p^b ~|~ p^{c(n) - c(k) - c(n-k)}$, và hệ số nhị thức bằng $0$.

### Hệ số nhị thức theo modulo bất kỳ { #binomial-coefficient-modulo-an-arbitrary-number }

Bây giờ ta tính hệ số nhị thức theo một modulo $m$ bất kỳ.

Giả sử phân tích thừa số nguyên tố của $m$ là $m = p_1^{e_1} p_2^{e_2} \cdots p_h^{e_h}$.
Ta có thể tính hệ số nhị thức theo modulo $p_i^{e_i}$ với mọi $i$.
Điều này cho ta $h$ đồng dư thức khác nhau.
Vì các modulo $p_i^{e_i}$ đôi một nguyên tố cùng nhau, ta có thể áp dụng [định lý thặng dư Trung Hoa](../algebra/chinese-remainder-theorem.md) để tính hệ số nhị thức theo modulo là tích của các modulo đó, và đó chính là hệ số nhị thức theo modulo $m$ cần tìm.

### Hệ số nhị thức với $n$ lớn và modulo nhỏ { #binomial-coefficient-for-large-n-and-small-modulo data-toc-label="Hệ số nhị thức với n lớn và modulo nhỏ" }

Khi $n$ quá lớn, các thuật toán $\mathcal{O}(n)$ bàn ở trên trở nên không khả thi. Tuy nhiên, nếu modulo $m$ nhỏ thì vẫn có cách tính $\binom{n}{k} \bmod m$.

Khi modulo $m$ là số nguyên tố, có 2 lựa chọn:

* Có thể áp dụng [định lý Lucas](https://en.wikipedia.org/wiki/Lucas's_theorem), định lý này tách bài toán tính $\binom{n}{k} \bmod m$ thành $\log_m n$ bài toán dạng $\binom{x_i}{y_i} \bmod m$ với $x_i, y_i < m$. Nếu mỗi hệ số thu gọn được tính bằng giai thừa và nghịch đảo giai thừa đã tính trước thì độ phức tạp là $\mathcal{O}(m + \log_m n)$.
* Có thể dùng phương pháp tính [giai thừa modulo P](../algebra/factorial-modulo.md) để lấy các giá trị $g$ và $c$ cần thiết, rồi dùng chúng như mô tả ở mục [modulo lũy thừa nguyên tố](#mod-prime-pow). Cách này tốn $\mathcal{O}(m \log_m n)$.

Khi $m$ không phải số nguyên tố nhưng không chia hết cho số chính phương nào lớn hơn 1 (square-free), ta có thể tìm các thừa số nguyên tố của $m$, tính hệ số theo modulo từng thừa số nguyên tố bằng một trong hai phương pháp trên, rồi thu được đáp số chung nhờ định lý thặng dư Trung Hoa.

Khi $m$ không phải là square-free, có thể áp dụng [dạng tổng quát của định lý Lucas cho lũy thừa nguyên tố](https://web.archive.org/web/20170202003812/http://www.dms.umontreal.ca/~andrew/PDF/BinCoeff.pdf) thay cho định lý Lucas.


## Bài tập luyện tập { #practice-problems }
* [Codechef - Number of ways](https://www.codechef.com/LTIME24/problems/NWAYS/)
* [Codeforces - Curious Array](http://codeforces.com/problemset/problem/407/C)
* [LightOj - Necklaces](http://www.lightoj.com/volume_showproblem.php?problem=1419)
* [HACKEREARTH: Binomial Coefficient](https://www.hackerearth.com/problem/algorithm/binomial-coefficient-1/description/)
* [SPOJ - Ada and Teams](http://www.spoj.com/problems/ADATEAMS/)
* [SPOJ - Greedy Walking](http://www.spoj.com/problems/UCV2013E/)
* [UVa 13214 - The Robot's Grid](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=5137)
* [SPOJ - Good Predictions](http://www.spoj.com/problems/GOODB/)
* [SPOJ - Card Game](http://www.spoj.com/problems/HC12/)
* [SPOJ - Topper Rama Rao](http://www.spoj.com/problems/HLP_RAMS/)
* [UVa 13184 - Counting Edges and Graphs](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=5095)
* [Codeforces - Anton and School 2](http://codeforces.com/contest/785/problem/D)
* [Codeforces - Bacterial Melee](http://codeforces.com/contest/760/problem/F)
* [Codeforces - Points, Lines and Ready-made Titles](http://codeforces.com/contest/872/problem/E)
* [SPOJ - The Ultimate Riddle](https://www.spoj.com/problems/DCEPC13D/)
* [CodeChef - Long Sandwich](https://www.codechef.com/MAY17/problems/SANDWICH/)
* [Codeforces - Placing Jinas](https://codeforces.com/problemset/problem/1696/E)

## Tài liệu tham khảo { #references }
* [Blog fishi.devtail.io](https://fishi.devtail.io/weblog/2015/06/25/computing-large-binomial-coefficients-modulo-prime-non-prime/)
* [Question on Mathematics StackExchange](https://math.stackexchange.com/questions/95491/n-choose-k-bmod-m-using-chinese-remainder-theorem)
* [Question on CodeChef Discuss](https://discuss.codechef.com/questions/98129/your-approach-to-solve-sandwich)
