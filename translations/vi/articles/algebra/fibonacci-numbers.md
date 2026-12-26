---
tags:
  - Translated
e_maxx_link: fibonacci_numbers
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/fibonacci-numbers.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Dãy Fibonacci

Dãy Fibonacci được định nghĩa như sau:

$$F_0 = 0, F_1 = 1, F_n = F_{n-1} + F_{n-2}$$

Các số hạng đầu tiên của dãy ([OEIS A000045](http://oeis.org/A000045)) là:

$$0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, ...$$

## Tính chất

Dãy Fibonacci có nhiều tính chất thú vị. Dưới đây là một số tính chất:

* Đẳng thức Cassini:

$$F_{n-1} F_{n+1} - F_n^2 = (-1)^n$$

> Có thể chứng minh đẳng thức này bằng quy nạp. Chứng minh một dòng của Knuth dựa trên định thức của dạng ma trận $2 \times 2$ ở phần dưới.

* Quy tắc “cộng”:

$$F_{n+k} = F_k F_{n+1} + F_{k-1} F_n$$

* Áp dụng đẳng thức trên với $k = n$, ta được:

$$F_{2n} = F_n (F_{n+1} + F_{n-1})$$

* Từ đó, có thể chứng minh bằng quy nạp rằng với mọi số nguyên dương $k$, $F_{nk}$ là bội của $F_n$.

* Với $n \ge 3$, mệnh đề đảo cũng đúng: nếu $F_m$ là bội của $F_n$ thì $m$ là bội của $n$.

* Đẳng thức về ước chung lớn nhất:

$$GCD(F_m, F_n) = F_{GCD(m, n)}$$

* Các số Fibonacci là đầu vào khiến thuật toán Euclid chạy tệ nhất (xem định lý Lame trong bài [Thuật toán Euclid](euclid-algorithm.md)).

## Mã hóa Fibonacci

Có thể dùng dãy Fibonacci để mã hóa số nguyên dương thành các từ mã nhị phân.
Theo định lý Zeckendorf, mọi số tự nhiên $n$ đều có thể biểu diễn duy nhất dưới dạng tổng các số Fibonacci:

$$N = F_{k_1} + F_{k_2} + \ldots + F_{k_r}$$

trong đó $k_1 \ge k_2 + 2,\ k_2 \ge k_3 + 2,\ \ldots,\ k_r \ge 2$ (tức là biểu diễn không được dùng hai số Fibonacci liên tiếp).

Do đó, mọi số đều có thể mã hóa duy nhất bằng mã Fibonacci.
Biểu diễn này có thể viết dưới dạng mã nhị phân $d_0 d_1 d_2 \dots d_s 1$, trong đó $d_i$ bằng $1$ nếu $F_{i+2}$ được dùng trong biểu diễn.
Ta thêm một bit $1$ vào cuối mã để đánh dấu kết thúc từ mã.
Đây là vị trí duy nhất có hai bit $1$ liên tiếp.

$$\begin{eqnarray}
1 &=& 1 &=& F_2 &=& (11)_F \\
2 &=& 2 &=& F_3 &=& (011)_F \\
6 &=& 5 + 1 &=& F_5 + F_2 &=& (10011)_F \\
8 &=& 8 &=& F_6 &=& (000011)_F \\
9 &=& 8 + 1 &=& F_6 + F_2 &=& (100011)_F \\
19 &=& 13 + 5 + 1 &=& F_7 + F_5 + F_2 &=& (1001011)_F
\end{eqnarray}$$

Có thể mã hóa số nguyên $n$ bằng một thuật toán tham lam đơn giản:

1. Duyệt các số Fibonacci từ lớn nhất đến nhỏ nhất cho đến khi tìm được số không lớn hơn $n$.
2. Giả sử số đó là $F_i$. Trừ $F_i$ khỏi $n$ và đặt bit $1$ ở vị trí $i-2$ trong từ mã (đánh chỉ số từ trái sang phải, bắt đầu từ $0$).
3. Lặp lại cho đến khi không còn số dư.
4. Thêm một bit $1$ cuối cùng để đánh dấu kết thúc từ mã.

Để giải mã một từ mã, trước tiên bỏ bit $1$ cuối cùng.
Sau đó, nếu bit thứ $i$ được bật (đánh chỉ số từ trái sang phải, bắt đầu từ $0$), cộng $F_{i+2}$ vào giá trị cần giải mã.

## Công thức tính số Fibonacci thứ $n$

### Biểu thức dạng đóng

Công thức sau thường được gọi là “công thức Binet”, dù nó đã được de Moivre biết đến từ trước:

$$F_n = \frac{\left(\frac{1 + \sqrt{5}}{2}\right)^n - \left(\frac{1 - \sqrt{5}}{2}\right)^n}{\sqrt{5}}$$

Công thức này dễ chứng minh bằng quy nạp, nhưng cũng có thể suy ra từ khái niệm hàm sinh hoặc bằng cách giải một phương trình hàm.

Có thể nhận thấy trị tuyệt đối của số hạng thứ hai luôn nhỏ hơn $1$ và giảm rất nhanh theo hàm mũ.
Vì vậy, chỉ riêng số hạng thứ nhất đã “gần bằng” $F_n$.
Có thể viết chính xác điều này như sau:

$$F_n = \left[\frac{\left(\frac{1 + \sqrt{5}}{2}\right)^n}{\sqrt{5}}\right]$$

Trong đó, dấu ngoặc vuông biểu thị phép làm tròn đến số nguyên gần nhất.

Hai công thức này đòi hỏi độ chính xác rất cao khi tính với số thập phân, nên ít hữu ích trong các phép tính thực tế.

### Tính số Fibonacci trong thời gian tuyến tính

Dễ dàng tìm số Fibonacci thứ $n$ trong $O(n)$ bằng cách lần lượt tính các số cho đến $n$.
Tuy nhiên, như sẽ thấy bên dưới, còn có các cách nhanh hơn.

Trước tiên, ta có thể dùng cách lặp dựa trên công thức $F_n = F_{n-1} + F_{n-2}$.
Cài đặt chỉ cần lưu hai giá trị gần nhất, bắt đầu từ hai trường hợp cơ sở $F_0$ và $F_1$:

```{.cpp file=fibonacci_linear}
int fib(int n) {
    int a = 0;
    int b = 1;
    for (int i = 0; i < n; i++) {
        int tmp = a + b;
        a = b;
        b = tmp;
    }
    return a;
}
```

Như vậy, ta có lời giải tuyến tính với thời gian $O(n)$ và bộ nhớ phụ $O(1)$.

### Dạng ma trận

Để chuyển từ $(F_n, F_{n-1})$ sang $(F_{n+1}, F_n)$, ta có thể biểu diễn hệ thức truy hồi tuyến tính bằng phép nhân ma trận $2 \times 2$:

$$
\begin{pmatrix}
1 & 1 \\
1 & 0
\end{pmatrix}
\begin{pmatrix}
F_n \\
F_{n-1}
\end{pmatrix}
=
\begin{pmatrix}
F_n + F_{n-1}  \\
F_{n}
\end{pmatrix}
=
\begin{pmatrix}
F_{n+1}  \\
F_{n}
\end{pmatrix}
$$

Nhờ đó, có thể xem việc lặp hệ thức truy hồi là phép nhân ma trận lặp lại, với một số tính chất hữu ích.
Đặc biệt:

$$
\begin{pmatrix}
1 & 1 \\
1 & 0
\end{pmatrix}^n
\begin{pmatrix}
F_1 \\
F_0
\end{pmatrix}
=
\begin{pmatrix}
F_{n+1}  \\
F_{n}
\end{pmatrix}
$$

Trong đó $F_1 = 1, F_0 = 0$.
Thực ra, vì

$$
\begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}
= \begin{pmatrix} F_2 & F_1 \\ F_1 & F_0 \end{pmatrix}
$$

ta có thể dùng trực tiếp ma trận này:

$$
\begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}^n
= \begin{pmatrix} F_{n+1} & F_n \\ F_n & F_{n-1} \end{pmatrix}
$$

Do đó, để tính $F_n$ trong $O(\log n)$, ta cần lũy thừa ma trận này lên $n$ (xem [Lũy thừa nhị phân](binary-exp.md)).

```{.cpp file=fibonacci_matrix}
struct matrix {
    long long mat[2][2];
    matrix friend operator *(const matrix &a, const matrix &b){
        matrix c;
        for (int i = 0; i < 2; i++) {
          for (int j = 0; j < 2; j++) {
              c.mat[i][j] = 0;
              for (int k = 0; k < 2; k++) {
                  c.mat[i][j] += a.mat[i][k] * b.mat[k][j];
              }
          }
        }
        return c;
    }
};

matrix matpow(matrix base, long long n) {
    matrix ans{ {
      {1, 0},
      {0, 1}
    } };
    while (n) {
        if(n&1)
            ans = ans*base;
        base = base*base;
        n >>= 1;
    }
    return ans;
}

long long fib(int n) {
    matrix base{ {
      {1, 1},
      {1, 0}
    } };
    return matpow(base, n).mat[0][1];
}
```

### Phương pháp nhân đôi nhanh

Khai triển biểu thức ma trận ở trên với $n = 2\cdot k$:

$$
\begin{pmatrix}
F_{2k+1} & F_{2k}\\
F_{2k} & F_{2k-1}
\end{pmatrix}
=
\begin{pmatrix}
1 & 1\\
1 & 0
\end{pmatrix}^{2k}
=
\begin{pmatrix}
F_{k+1} & F_{k}\\
F_{k} & F_{k-1}
\end{pmatrix}
^2
$$

ta thu được các công thức đơn giản hơn:

$$ \begin{align}
F_{2k+1} &= F_{k+1}^2 + F_{k}^2 \\
F_{2k} &= F_k(F_{k+1}+F_{k-1}) = F_k (2F_{k+1} - F_{k})\\
\end{align}.$$

Dùng hai công thức trên, có thể tính các số Fibonacci bằng đoạn mã sau:

```{.cpp file=fibonacci_doubling}
pair<int, int> fib (int n) {
    if (n == 0)
        return {0, 1};

    auto p = fib(n >> 1);
    int c = p.first * (2 * p.second - p.first);
    int d = p.first * p.first + p.second * p.second;
    if (n & 1)
        return {d, c + d};
    else
        return {c, d};
}
```

Đoạn mã trên trả về cặp $F_n$ và $F_{n+1}$.

## Tính tuần hoàn modulo $p$

Xét dãy Fibonacci modulo $p$. Ta sẽ chứng minh dãy này tuần hoàn.

Ta chứng minh bằng phản chứng.
Xét $p^2 + 1$ cặp số Fibonacci đầu tiên khi lấy modulo $p$:

$$(F_0,\ F_1),\ (F_1,\ F_2),\ \ldots,\ (F_{p^2},\ F_{p^2 + 1})$$

Chỉ có $p$ số dư khác nhau theo modulo $p$, nên có nhiều nhất $p^2$ cặp số dư khác nhau.
Vì vậy, trong số các cặp trên phải có ít nhất hai cặp giống nhau.
Điều này đủ để chứng minh dãy tuần hoàn, vì mỗi số Fibonacci chỉ được xác định bởi hai số đứng trước nó.
Do đó, nếu hai cặp số liên tiếp lặp lại thì các số sau cặp đó cũng lặp lại theo cùng cách.

Tiếp theo, chọn hai cặp số dư giống nhau có chỉ số nhỏ nhất trong dãy.
Gọi chúng là $(F_a,\ F_{a + 1})$ và $(F_b,\ F_{b + 1})$.
Ta sẽ chứng minh $a = 0$.
Nếu không, hai cặp đứng trước là $(F_{a-1},\ F_a)$ và $(F_{b-1},\ F_b)$ cũng phải bằng nhau theo tính chất của dãy Fibonacci.
Điều này mâu thuẫn với việc ta đã chọn các cặp có chỉ số nhỏ nhất.
Vậy dãy không có tiền chu kỳ, tức là tuần hoàn ngay từ $F_0$.

## Bài tập thực hành

* [SPOJ - Euclid Algorithm Revisited](http://www.spoj.com/problems/MAIN74/)
* [SPOJ - Fibonacci Sum](http://www.spoj.com/problems/FIBOSUM/)
* [HackerRank - Is Fibo](https://www.hackerrank.com/challenges/is-fibo/problem)
* [Project Euler - Even Fibonacci numbers](https://www.hackerrank.com/contests/projecteuler/challenges/euler002/problem)
* [DMOJ - Fibonacci Sequence](https://dmoj.ca/problem/fibonacci)
* [DMOJ - Fibonacci Sequence (Harder)](https://dmoj.ca/problem/fibonacci2)
* [DMOJ UCLV - Numbered sequence of pencils](https://dmoj.uclv.edu.cu/problem/secnum)
* [DMOJ UCLV - Fibonacci 2D](https://dmoj.uclv.edu.cu/problem/fibonacci)
* [DMOJ UCLV - fibonacci calculation](https://dmoj.uclv.edu.cu/problem/fibonaccicalculatio)
* [LightOJ - Number Sequence](https://lightoj.com/problem/number-sequence)
* [Codeforces - C. Fibonacci](https://codeforces.com/problemset/gymProblem/102644/C)
* [Codeforces - A. Hexadecimal's theorem](https://codeforces.com/problemset/problem/199/A)
* [Codeforces - B. Blackboard Fibonacci](https://codeforces.com/problemset/problem/217/B)
* [Codeforces - E. Fibonacci Number](https://codeforces.com/problemset/problem/193/E)
