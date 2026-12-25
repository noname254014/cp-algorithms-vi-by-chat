---
tags:
  - Original
---

# Số lượng ước / tổng các ước { #number-of-divisors-sum-of-divisors }

Trong bài viết này, ta bàn cách tính số lượng ước $d(n)$ và tổng các ước $\sigma(n)$ của một số $n$ cho trước.

## Số lượng ước { #number-of-divisors }

Các thừa số nguyên tố của một ước $d$, tính cả bội số (số lần xuất hiện), bắt buộc phải tạo thành một tập đa phần tử con (submultiset) của tập các thừa số nguyên tố của $n$; ví dụ $6 = 2 \cdot 3$ là ước của $60 = 2^2 \cdot 3 \cdot 5$.
Vì vậy, ta chỉ cần đếm số tập đa phần tử con khác nhau của phân tích thừa số nguyên tố của $n$.

Một tập hợp có $x$ phần tử phân biệt có $2^x$ tập con.
Tuy nhiên trong trường hợp của chúng ta, một số thừa số nguyên tố có thể xuất hiện nhiều lần trong phân tích của $n$, nên ta đang chọn từ một tập đa phần tử (multiset) chứ không phải một tập hợp thông thường.

Nếu một thừa số nguyên tố $p$ xuất hiện $e$ lần trong phân tích thừa số nguyên tố của $n$, ta có thể lấy thừa số $p$ tối đa $e$ lần trong tập đa phần tử con.
Điều đó nghĩa là ta có $e+1$ lựa chọn.

Do đó nếu phân tích thừa số nguyên tố của $n$ là $p_1^{e_1} \cdot p_2^{e_2} \cdots p_k^{e_k}$, trong đó các $p_i$ là các số nguyên tố phân biệt, thì số lượng ước là:

$$d(n) = (e_1 + 1) \cdot (e_2 + 1) \cdots (e_k + 1)$$

Một cách hình dung khác như sau:

* Nếu chỉ có một ước nguyên tố phân biệt $n = p_1^{e_1}$, thì hiển nhiên có $e_1 + 1$ ước ($1, p_1, p_1^2, \dots, p_1^{e_1}$).

* Nếu có hai ước nguyên tố phân biệt $n = p_1^{e_1} \cdot p_2^{e_2}$, ta có thể sắp xếp tất cả các ước thành dạng bảng.

$$\begin{array}{c|ccccc}
& 1 & p_2 & p_2^2 & \dots & p_2^{e_2} \\\\\hline
1 & 1 & p_2 & p_2^2 & \dots & p_2^{e_2} \\\\
p_1 & p_1 & p_1 \cdot p_2 & p_1 \cdot p_2^2 & \dots & p_1 \cdot p_2^{e_2} \\\\
p_1^2 & p_1^2 & p_1^2 \cdot p_2 & p_1^2 \cdot p_2^2 & \dots & p_1^2 \cdot p_2^{e_2} \\\\
\vdots & \vdots & \vdots & \vdots & \ddots & \vdots \\\\
p_1^{e_1} & p_1^{e_1} & p_1^{e_1} \cdot p_2 & p_1^{e_1} \cdot p_2^2 & \dots & p_1^{e_1} \cdot p_2^{e_2} \\\\
\end{array}$$

Nên số lượng ước hiển nhiên là $(e_1 + 1) \cdot (e_2 + 1)$.

* Lập luận tương tự áp dụng khi có nhiều hơn hai thừa số nguyên tố phân biệt.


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

## Tổng các ước { #sum-of-divisors }

Ta có thể dùng cùng lập luận của mục trước.

* Nếu chỉ có một ước nguyên tố phân biệt $n = p_1^{e_1}$, thì tổng là:

$$1 + p_1 + p_1^2 + \dots + p_1^{e_1} = \frac{p_1^{e_1 + 1} - 1}{p_1 - 1}$$

* Nếu có hai ước nguyên tố phân biệt $n = p_1^{e_1} \cdot p_2^{e_2}$, ta lập cùng bảng như trước.
  Điểm khác duy nhất là giờ ta muốn tính tổng thay vì đếm số phần tử.
  Dễ thấy tổng của mọi tổ hợp có thể viết dưới dạng:

$$\left(1 + p_1 + p_1^2 + \dots + p_1^{e_1}\right) \cdot \left(1 + p_2 + p_2^2 + \dots + p_2^{e_2}\right)$$

$$ = \frac{p_1^{e_1 + 1} - 1}{p_1 - 1} \cdot \frac{p_2^{e_2 + 1} - 1}{p_2 - 1}$$

* Tổng quát, với $n = p_1^{e_1} \cdot p_2^{e_2} \cdots p_k^{e_k}$, ta thu được công thức:

$$\sigma(n) = \frac{p_1^{e_1 + 1} - 1}{p_1 - 1} \cdot \frac{p_2^{e_2 + 1} - 1}{p_2 - 1} \cdots \frac{p_k^{e_k + 1} - 1}{p_k - 1}$$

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

## Hàm nhân tính { #multiplicative-functions }

Một hàm nhân tính (multiplicative function) là hàm $f(x)$ thỏa mãn

$$f(a \cdot b) = f(a) \cdot f(b)$$

nếu $a$ và $b$ nguyên tố cùng nhau.

Cả $d(n)$ và $\sigma(n)$ đều là các hàm nhân tính.

Các hàm nhân tính có rất nhiều tính chất thú vị, có thể rất hữu ích trong các bài toán lý thuyết số.
Chẳng hạn tích chập Dirichlet (Dirichlet convolution) của hai hàm nhân tính cũng là một hàm nhân tính.

## Bài tập luyện tập { #practice-problems }

  - [SPOJ - COMDIV](https://www.spoj.com/problems/COMDIV/)
  - [SPOJ - DIVSUM](https://www.spoj.com/problems/DIVSUM/)
  - [SPOJ - DIVSUM2](https://www.spoj.com/problems/DIVSUM2/)
