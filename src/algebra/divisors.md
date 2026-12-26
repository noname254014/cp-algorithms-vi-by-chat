---
tags:
  - Original
---

# Số lượng ước và tổng các ước (Number of divisors / sum of divisors) {: #number-of-divisors-sum-of-divisors}

Bài viết trình bày cách tính số lượng ước $d(n)$ và tổng các ước $\sigma(n)$ của một số nguyên dương $n$.

## Số lượng ước (Number of divisors) {: #number-of-divisors}

Phân tích thừa số nguyên tố của một ước $d$ phải là một đa tập con của phân tích thừa số nguyên tố của $n$. Chẳng hạn, $6=2\cdot3$ là ước của $60=2^2\cdot3\cdot5$. Vì vậy, bài toán trở thành đếm tất cả các đa tập con khác nhau của phân tích thừa số nguyên tố của $n$.

Một tập hợp có $x$ phần tử phân biệt có $2^x$ tập con. Tuy nhiên, trong phân tích thừa số nguyên tố, cùng một thừa số có thể xuất hiện nhiều lần, nên ta phải xét đa tập thay vì tập hợp thông thường.

Giả sử thừa số nguyên tố $p$ xuất hiện $e$ lần trong phân tích của $n$. Khi tạo một ước, ta có thể chọn $p$ từ 0 đến $e$ lần, tức có $e+1$ lựa chọn.

Do đó, nếu:

$$n=p_1^{e_1}\cdot p_2^{e_2}\cdots p_k^{e_k},$$

trong đó các $p_i$ là những số nguyên tố phân biệt, thì số lượng ước của $n$ là:

$$d(n)=(e_1+1)\cdot(e_2+1)\cdots(e_k+1)$$

Có thể hình dung công thức này qua các trường hợp đơn giản:

- Nếu chỉ có một thừa số nguyên tố phân biệt, $n=p_1^{e_1}$, các ước là $1,p_1,p_1^2,\ldots,p_1^{e_1}$, nên có $e_1+1$ ước.
- Nếu có hai thừa số nguyên tố phân biệt, $n=p_1^{e_1}p_2^{e_2}$, mọi ước có dạng $p_1^i p_2^j$ với $0\le i\le e_1$ và $0\le j\le e_2$. Có $(e_1+1)(e_2+1)$ cách chọn cặp $(i,j)$.
- Lập luận tương tự áp dụng cho số lượng thừa số nguyên tố phân biệt bất kỳ.

```cpp
long long numberOfDivisors(long long num) {
    long long total = 1;
    for (int i = 2; (long long)i * i <= num; i++) {
        if (num % i == 0) {
            int e = 0;
            do {
                e++;
                num /= i;
            } while (num % i == 0);
            total *= e + 1;
        }
    }
    if (num > 1) {
        total *= 2;
    }
    return total;
}
```

## Tổng các ước (Sum of divisors) {: #sum-of-divisors}

Ta sử dụng cách phân tích tương tự.

- Nếu $n$ chỉ có một thừa số nguyên tố phân biệt, $n=p_1^{e_1}$, tổng các ước là:

$$1+p_1+p_1^2+\dots+p_1^{e_1}=\frac{p_1^{e_1+1}-1}{p_1-1}$$

- Nếu $n=p_1^{e_1}p_2^{e_2}$, mỗi ước được tạo bằng cách chọn một lũy thừa của $p_1$ và một lũy thừa của $p_2$. Tổng của tất cả các ước do đó bằng:

$$\left(1+p_1+p_1^2+\dots+p_1^{e_1}\right)\left(1+p_2+p_2^2+\dots+p_2^{e_2}\right)$$

$$=\frac{p_1^{e_1+1}-1}{p_1-1}\cdot\frac{p_2^{e_2+1}-1}{p_2-1}$$

- Tổng quát, nếu $n=p_1^{e_1}p_2^{e_2}\cdots p_k^{e_k}$, ta có:

$$\sigma(n)=\frac{p_1^{e_1+1}-1}{p_1-1}\cdot\frac{p_2^{e_2+1}-1}{p_2-1}\cdots\frac{p_k^{e_k+1}-1}{p_k-1}$$

```cpp
long long SumOfDivisors(long long num) {
    long long total = 1;

    for (int i = 2; (long long)i * i <= num; i++) {
        if (num % i == 0) {
            int e = 0;
            do {
                e++;
                num /= i;
            } while (num % i == 0);

            long long sum = 0, pow = 1;
            do {
                sum += pow;
                pow *= i;
            } while (e-- > 0);
            total *= sum;
        }
    }
    if (num > 1) {
        total *= (1 + num);
    }
    return total;
}
```

## Hàm nhân tính (Multiplicative functions) {: #multiplicative-functions}

Một hàm số học $f(x)$ được gọi là **hàm nhân tính** nếu:

$$f(a\cdot b)=f(a)\cdot f(b)$$

với mọi cặp số nguyên tố cùng nhau $a$ và $b$.

Cả $d(n)$ và $\sigma(n)$ đều là hàm nhân tính. Các hàm này có nhiều tính chất hữu ích trong lý thuyết số. Ví dụ, tích chập Dirichlet của hai hàm nhân tính cũng là một hàm nhân tính.

## Bài tập luyện tập {: #practice-problems}

- [SPOJ - COMDIV](https://www.spoj.com/problems/COMDIV/)
- [SPOJ - DIVSUM](https://www.spoj.com/problems/DIVSUM/)
- [SPOJ - DIVSUM2](https://www.spoj.com/problems/DIVSUM2/)
