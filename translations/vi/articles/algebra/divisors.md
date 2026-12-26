---
tags:
  - Original
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/divisors.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Số lượng ước / tổng các ước

Trong bài này, ta xét cách tính số lượng ước $d(n)$ và tổng các ước $\sigma(n)$ của một số $n$ cho trước.

## Số lượng ước

Các thừa số nguyên tố của một ước $d$, tính cả số lần xuất hiện, phải tạo thành một đa tập con của các thừa số nguyên tố của $n$. Chẳng hạn, $6 = 2 \cdot 3$ là ước của $60 = 2^2 \cdot 3 \cdot 5$. Vì vậy, ta chỉ cần đếm tất cả các đa tập con khác nhau của phân tích thừa số nguyên tố của $n$.

Một tập hợp có $x$ phần tử phân biệt có $2^x$ tập con. Tuy nhiên, trong trường hợp này, một số thừa số nguyên tố có thể xuất hiện nhiều lần trong phân tích của $n$, nên ta đang chọn từ một đa tập chứ không phải một tập hợp.

Nếu thừa số nguyên tố $p$ xuất hiện $e$ lần trong phân tích của $n$, ta có thể chọn thừa số $p$ từ 0 đến $e$ lần trong đa tập con, tức có $e+1$ lựa chọn.

Do đó, nếu phân tích thừa số nguyên tố của $n$ là $p_1^{e_1} \cdot p_2^{e_2} \cdots p_k^{e_k}$, trong đó các $p_i$ là những số nguyên tố phân biệt, thì số lượng ước là:

$$d(n) = (e_1 + 1) \cdot (e_2 + 1) \cdots (e_k + 1)$$

Có thể hình dung như sau:

* Nếu chỉ có một ước nguyên tố phân biệt, $n = p_1^{e_1}$, thì hiển nhiên có $e_1 + 1$ ước ($1, p_1, p_1^2, \dots, p_1^{e_1}$).

* Nếu có hai ước nguyên tố phân biệt, $n = p_1^{e_1} \cdot p_2^{e_2}$, ta có thể sắp xếp các ước thành bảng:

$$\begin{array}{c|ccccc}
& 1 & p_2 & p_2^2 & \dots & p_2^{e_2} \\\\\hline
1 & 1 & p_2 & p_2^2 & \dots & p_2^{e_2} \\\\
p_1 & p_1 & p_1 \cdot p_2 & p_1 \cdot p_2^2 & \dots & p_1 \cdot p_2^{e_2} \\\\
p_1^2 & p_1^2 & p_1^2 \cdot p_2 & p_1^2 \cdot p_2^2 & \dots & p_1^2 \cdot p_2^{e_2} \\\\
\vdots & \vdots & \vdots & \vdots & \ddots & \vdots \\\\
p_1^{e_1} & p_1^{e_1} & p_1^{e_1} \cdot p_2 & p_1^{e_1} \cdot p_2^2 & \dots & p_1^{e_1} \cdot p_2^{e_2} \\\\
\end{array}$$

Vì vậy, số lượng ước là $(e_1 + 1) \cdot (e_2 + 1)$.

* Có thể lập luận tương tự nếu có nhiều hơn hai thừa số nguyên tố phân biệt.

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

## Tổng các ước

Ta có thể dùng lập luận tương tự phần trước.

* Nếu chỉ có một ước nguyên tố phân biệt, $n = p_1^{e_1}$, thì tổng các ước là:

$$1 + p_1 + p_1^2 + \dots + p_1^{e_1} = \frac{p_1^{e_1 + 1} - 1}{p_1 - 1}$$

* Nếu có hai ước nguyên tố phân biệt, $n = p_1^{e_1} \cdot p_2^{e_2}$, ta có thể lập bảng tương tự như trên. Điểm khác biệt duy nhất là giờ ta cần tính tổng thay vì đếm số phần tử. Có thể thấy tổng của mọi tổ hợp là:

$$\left(1 + p_1 + p_1^2 + \dots + p_1^{e_1}\right) \cdot \left(1 + p_2 + p_2^2 + \dots + p_2^{e_2}\right)$$

$$ = \frac{p_1^{e_1 + 1} - 1}{p_1 - 1} \cdot \frac{p_2^{e_2 + 1} - 1}{p_2 - 1}$$

* Tổng quát, với $n = p_1^{e_1} \cdot p_2^{e_2} \cdots p_k^{e_k}$, ta có công thức:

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

## Hàm nhân tính

Hàm nhân tính là hàm $f(x)$ thỏa mãn

$$f(a \cdot b) = f(a) \cdot f(b)$$

khi $a$ và $b$ nguyên tố cùng nhau.

Cả $d(n)$ và $\sigma(n)$ đều là các hàm nhân tính.

Hàm nhân tính có rất nhiều tính chất thú vị, hữu ích trong các bài toán lý thuyết số. Chẳng hạn, tích chập Dirichlet của hai hàm nhân tính cũng là một hàm nhân tính.

## Bài tập thực hành

  - [SPOJ - COMDIV](https://www.spoj.com/problems/COMDIV/)
  - [SPOJ - DIVSUM](https://www.spoj.com/problems/DIVSUM/)
  - [SPOJ - DIVSUM2](https://www.spoj.com/problems/DIVSUM2/)
