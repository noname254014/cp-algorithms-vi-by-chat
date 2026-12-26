---
title: Factorial modulo p
tags:
  - Translated
e_maxx_link: modular_factorial
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/factorial-modulo.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Giai thừa modulo $p$

Trong một số bài toán, ta cần xét các công thức phức tạp modulo một số nguyên tố $p$, trong đó cả tử số lẫn mẫu số đều chứa giai thừa, chẳng hạn công thức tính hệ số nhị thức. Ta xét trường hợp $p$ tương đối nhỏ. Bài toán chỉ có ý nghĩa khi các giai thừa xuất hiện ở cả tử và mẫu của phân số. Nếu không, $p!$ và các số hạng tiếp theo sẽ đồng dư với 0. Nhưng trong phân số, các thừa số $p$ có thể triệt tiêu nhau, khiến biểu thức thu được khác 0 modulo $p$.

Cụ thể, ta cần tính $n! \bmod p$ nhưng bỏ qua mọi thừa số $p$ xuất hiện trong giai thừa. Hãy tưởng tượng ta phân tích $n!$ thành thừa số nguyên tố, bỏ tất cả thừa số $p$, rồi tính tích còn lại modulo $p$. Ký hiệu giai thừa *đã hiệu chỉnh* này là $n!_{\%p}$. Chẳng hạn:

$$7!_{\%p} \equiv 1 \cdot 2 \cdot \underbrace{1}_{3} \cdot 4 \cdot 5 \underbrace{2}_{6} \cdot 7 \equiv 2 \bmod 3.$$

Tính hiệu quả giai thừa đã hiệu chỉnh giúp ta nhanh chóng tính giá trị của nhiều công thức tổ hợp (ví dụ, [hệ số nhị thức](../combinatorics/binomial-coefficients.md)).

## Thuật toán

Trước tiên, viết tường minh giai thừa đã hiệu chỉnh:

$$\begin{eqnarray}
n!_{\%p} &=& 1 \cdot 2 \cdot 3 \cdot \ldots \cdot (p-2) \cdot (p-1) \cdot \underbrace{1}_{p} \cdot (p+1) \cdot (p+2) \cdot \ldots \cdot (2p-1) \cdot \underbrace{2}_{2p} \\
 & &\quad \cdot (2p+1) \cdot \ldots \cdot (p^2-1) \cdot \underbrace{1}_{p^2} \cdot (p^2 +1) \cdot \ldots \cdot n \pmod{p} \\\
&=& 1 \cdot 2 \cdot 3 \cdot \ldots \cdot (p-2) \cdot (p-1) \cdot \underbrace{1}_{p} \cdot 1 \cdot 2 \cdot \ldots \cdot (p-1) \cdot \underbrace{2}_{2p} \cdot 1 \cdot 2 \\
& &\quad \cdot \ldots \cdot (p-1) \cdot \underbrace{1}_{p^2} \cdot 1 \cdot 2 \cdot \ldots \cdot (n \bmod p) \pmod{p}
\end{eqnarray}$$

Có thể thấy giai thừa được chia thành các khối có cùng độ dài, ngoại trừ khối cuối.

$$\begin{eqnarray}
n!_{\%p}&=& \underbrace{1 \cdot 2 \cdot 3 \cdot \ldots \cdot (p-2) \cdot (p-1) \cdot 1}_{1\text{st}} \cdot \underbrace{1 \cdot 2 \cdot 3 \cdot \ldots \cdot (p-2) \cdot (p-1) \cdot 2}_{2\text{nd}} \cdot \ldots \\\
& & \cdot \underbrace{1 \cdot 2 \cdot 3 \cdot \ldots \cdot (p-2) \cdot (p-1) \cdot 1}_{p\text{th}} \cdot \ldots \cdot \quad \underbrace{1 \cdot 2 \cdot \cdot \ldots \cdot (n \bmod p)}_{\text{tail}} \pmod{p}.
\end{eqnarray}$$

Phần chính của các khối dễ tính — chính là $(p-1)! \ \mathrm{mod}\ p$. Ta có thể tính bằng chương trình hoặc áp dụng định lý Wilson: với mọi số nguyên tố $p$, $(p-1)! \bmod p = -1$.

Có đúng $\lfloor \frac{n}{p} \rfloor$ khối như vậy, nên ta cần tính $(-1)^{\lfloor \frac{n}{p} \rfloor}$. Có thể tính trong thời gian logarit bằng [lũy thừa nhị phân](binary-exp.md). Tuy nhiên, kết quả chỉ luân phiên giữa $-1$ và $1$, nên chỉ cần xét tính chẵn lẻ của số mũ; nếu số mũ lẻ thì nhân kết quả với $-1$. Thay cho phép nhân, ta cũng có thể lấy $p$ trừ đi kết quả hiện tại.

Giá trị của khối cuối chưa đầy có thể được tính riêng trong $O(p)$.

Phần còn lại là các phần tử cuối của mỗi khối. Bỏ qua các phần tử đã xử lý, ta thấy quy luật sau:

$$n!_{\%p} = \underbrace{ \ldots \cdot 1 } \cdot \underbrace{ \ldots \cdot 2} \cdot \ldots \cdot \underbrace{ \ldots \cdot (p-1)} \cdot \underbrace{ \ldots \cdot 1 } \cdot \underbrace{ \ldots \cdot 1} \cdot \underbrace{ \ldots \cdot 2} \cdots$$

Đây lại là một giai thừa *đã hiệu chỉnh*, nhưng với kích thước nhỏ hơn nhiều: $\lfloor n / p \rfloor !_{\%p}$.

Như vậy, khi tính $n!_{\%p}$, ta thực hiện $O(p)$ phép toán rồi còn phải tính $\lfloor n / p \rfloor !_{\%p}$. Ta thu được công thức đệ quy. Độ sâu đệ quy là $O(\log_p n)$, nên độ phức tạp tiệm cận tổng thể của thuật toán là $O(p \log_p n)$.

Nếu tính trước các giai thừa $0!,~ 1!,~ 2!,~ \dots,~ (p-1)!$ modulo $p$, độ phức tạp giảm còn $O(\log_p n)$.

## Cài đặt

Không cần dùng đệ quy vì đây là trường hợp đệ quy đuôi, có thể dễ dàng chuyển thành vòng lặp. Cài đặt sau tính trước các giai thừa $0!,~ 1!,~ \dots,~ (p-1)!$, nên thời gian chạy là $O(p + \log_p n)$. Nếu cần gọi hàm nhiều lần, có thể chuyển bước tính trước ra ngoài hàm; khi đó mỗi lần tính $n!_{\%p}$ chỉ cần $O(\log_p n)$.

```cpp
int factmod(int n, int p) {
    vector<int> f(p);
    f[0] = 1;
    for (int i = 1; i < p; i++)
        f[i] = f[i-1] * i % p;

    int res = 1;
    while (n > 1) {
        if ((n/p) % 2)
            res = p - res;
        res = res * f[n%p] % p;
        n /= p;
    }
    return res;
}
```

Nếu bộ nhớ hạn chế và không thể lưu toàn bộ giai thừa, ta cũng có thể chỉ ghi nhớ các giai thừa cần dùng, sắp xếp chúng, rồi duyệt một lượt để tính lần lượt $0!,~ 1!,~ 2!,~ \dots,~ (p-1)!$ mà không lưu toàn bộ các giá trị.

## Số mũ của $p$

Nếu muốn tính hệ số nhị thức modulo $p$, ta còn cần số mũ của $p$ trong $n!$, tức số lần $p$ xuất hiện trong phân tích thừa số nguyên tố của $n!$, hay số lần ta loại bỏ $p$ khi tính giai thừa đã hiệu chỉnh.

[Công thức Legendre](https://en.wikipedia.org/wiki/Legendre%27s_formula) cho phép tính đại lượng này trong $O(\log_p n)$. Công thức tính số mũ $\nu_p$ như sau:

$$\nu_p(n!) = \sum_{i=1}^{\infty} \left\lfloor \frac{n}{p^i} \right\rfloor$$

Từ đó ta có cài đặt:

```cpp
int multiplicity_factorial(int n, int p) {
    int count = 0;
    do {
        n /= p;
        count += n;
    } while (n);
    return count;
}
```

Có thể chứng minh công thức này dễ dàng bằng chính ý tưởng đã dùng ở các phần trước. Loại bỏ mọi phần tử không chứa thừa số $p$. Còn lại $\lfloor n/p \rfloor$ phần tử. Nếu bỏ thừa số $p$ khỏi mỗi phần tử đó, ta được tích $1 \cdot 2 \cdots \lfloor n/p \rfloor = \lfloor n/p \rfloor !$, và lại thu được một công thức truy hồi.
