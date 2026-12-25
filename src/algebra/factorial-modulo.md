---
title: Giai thừa modulo p
tags:
  - Translated
e_maxx_link: modular_factorial
---

# Giai thừa modulo $p$ { #factorial-modulo-p }

Trong một số trường hợp, ta cần xét các công thức phức tạp theo modulo một số nguyên tố $p$, trong đó giai thừa xuất hiện ở cả tử số lẫn mẫu số, chẳng hạn như công thức tính hệ số nhị thức.
Ta xét trường hợp $p$ tương đối nhỏ.
Bài toán này chỉ có ý nghĩa khi giai thừa xuất hiện ở cả tử số và mẫu số của phân số.
Nếu không, $p!$ và các số hạng sau đó sẽ rút gọn về không.
Nhưng trong phân số, các thừa số $p$ có thể triệt tiêu cho nhau, và biểu thức kết quả có thể khác không theo modulo $p$.

Vì vậy, phát biểu chặt chẽ của bài toán là: bạn muốn tính $n! \bmod p$ mà không tính đến tất cả các thừa số $p$ xuất hiện trong giai thừa.
Hãy tưởng tượng bạn viết phân tích thừa số nguyên tố của $n!$, bỏ đi mọi thừa số $p$, rồi tính tích theo modulo $p$.
Ta sẽ ký hiệu giai thừa *đã chỉnh sửa* này là $n!_{\%p}$.
Ví dụ, $7!_{\%p} \equiv 1 \cdot 2 \cdot \underbrace{1}_{3} \cdot 4 \cdot 5 \underbrace{2}_{6} \cdot 7 \equiv 2 \bmod 3$.

Biết cách tính hiệu quả giai thừa đã chỉnh sửa này cho phép ta tính nhanh giá trị của nhiều công thức tổ hợp (chẳng hạn [hệ số nhị thức](../combinatorics/binomial-coefficients.md)).

## Thuật toán { #algorithm }
Hãy viết tường minh giai thừa đã chỉnh sửa này.

$$\begin{eqnarray}
n!_{\%p} &=& 1 \cdot 2 \cdot 3 \cdot \ldots \cdot (p-2) \cdot (p-1) \cdot \underbrace{1}_{p} \cdot (p+1) \cdot (p+2) \cdot \ldots \cdot (2p-1) \cdot \underbrace{2}_{2p} \\
 & &\quad \cdot (2p+1) \cdot \ldots \cdot (p^2-1) \cdot \underbrace{1}_{p^2} \cdot (p^2 +1) \cdot \ldots \cdot n \pmod{p} \\\
&=& 1 \cdot 2 \cdot 3 \cdot \ldots \cdot (p-2) \cdot (p-1) \cdot \underbrace{1}_{p} \cdot 1 \cdot 2 \cdot \ldots \cdot (p-1) \cdot \underbrace{2}_{2p} \cdot 1 \cdot 2 \\
& &\quad \cdot \ldots \cdot (p-1) \cdot \underbrace{1}_{p^2} \cdot 1 \cdot 2 \cdot \ldots \cdot (n \bmod p) \pmod{p}
\end{eqnarray}$$

Có thể thấy rõ giai thừa được chia thành nhiều khối có cùng độ dài, trừ khối cuối cùng.

$$\begin{eqnarray}
n!_{\%p}&=& \underbrace{1 \cdot 2 \cdot 3 \cdot \ldots \cdot (p-2) \cdot (p-1) \cdot 1}_{1\text{ (thứ nhất)}} \cdot \underbrace{1 \cdot 2 \cdot 3 \cdot \ldots \cdot (p-2) \cdot (p-1) \cdot 2}_{2\text{ (thứ hai)}} \cdot \ldots \\\
& & \cdot \underbrace{1 \cdot 2 \cdot 3 \cdot \ldots \cdot (p-2) \cdot (p-1) \cdot 1}_{p\text{ (thứ p)}} \cdot \ldots \cdot \quad \underbrace{1 \cdot 2 \cdot \cdot \ldots \cdot (n \bmod p)}_{\text{phần đuôi}} \pmod{p}.
\end{eqnarray}$$

Phần chính của mỗi khối rất dễ tính — đó chỉ là $(p-1)!\ \mathrm{mod}\ p$.
Ta có thể tính bằng chương trình hoặc áp dụng định lý Wilson phát biểu rằng $(p-1)! \bmod p = -1$ với mọi số nguyên tố $p$.

Ta có đúng $\lfloor \frac{n}{p} \rfloor$ khối như vậy, do đó ta cần lũy thừa $-1$ lên số mũ $\lfloor \frac{n}{p} \rfloor$.
Việc này có thể làm trong thời gian logarit bằng [lũy thừa nhị phân](binary-exp.md); tuy nhiên ta cũng có thể nhận thấy kết quả chỉ đổi qua lại giữa $-1$ và $1$, nên ta chỉ cần xét tính chẵn lẻ của số mũ và nhân với $-1$ nếu số mũ lẻ.
Và thay vì nhân với $-1$, ta chỉ cần lấy $p$ trừ đi kết quả hiện tại.

Giá trị của khối không đầy đủ cuối cùng có thể tính riêng trong $O(p)$.


Lúc này chỉ còn lại phần tử cuối cùng của mỗi khối.
Nếu ẩn đi các phần tử đã xử lý, ta sẽ thấy quy luật sau:

$$n!_{\%p} = \underbrace{ \ldots \cdot 1 } \cdot \underbrace{ \ldots \cdot 2} \cdot \ldots \cdot \underbrace{ \ldots \cdot (p-1)} \cdot \underbrace{ \ldots \cdot 1 } \cdot \underbrace{ \ldots \cdot 1} \cdot \underbrace{ \ldots \cdot 2} \cdots$$

Đây lại là một giai thừa *đã chỉnh sửa*, chỉ với kích thước nhỏ hơn nhiều.
Nó chính là $\lfloor n / p \rfloor !_{\%p}$.

Như vậy, trong quá trình tính giai thừa *đã chỉnh sửa* $n!_{\%p}$, ta đã thực hiện $O(p)$ phép toán và bài toán quy về tính $\lfloor n / p \rfloor !_{\%p}$.
Ta thu được một công thức đệ quy.
Độ sâu đệ quy là $O(\log_p n)$, do đó độ phức tạp tiệm cận toàn bộ của thuật toán là $O(p \log_p n)$.

Lưu ý rằng nếu bạn tiền xử lý các giai thừa $0!,~ 1!,~ 2!,~ \dots,~ (p-1)!$ theo modulo $p$, thì độ phức tạp chỉ còn $O(\log_p n)$.


## Cài đặt { #implementation }

Ta không cần đệ quy vì đây là trường hợp đệ quy đuôi và do đó có thể dễ dàng cài đặt bằng vòng lặp.
Trong cài đặt dưới đây, ta tiền xử lý các giai thừa $0!,~ 1!,~ \dots,~ (p-1)!$, nên có thời gian chạy là $O(p + \log_p n)$.
Nếu bạn cần gọi hàm nhiều lần, có thể chuyển bước tiền xử lý ra ngoài hàm để mỗi lần tính $n!_{\%p}$ chỉ tốn thời gian $O(\log_p n)$.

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

Cách khác, nếu bộ nhớ có hạn và không thể lưu hết mọi giai thừa, bạn cũng có thể chỉ ghi nhớ những giá trị giai thừa cần dùng, sắp xếp chúng, rồi tính tất cả trong một lượt bằng cách tính $0!,~ 1!,~ 2!,~ \dots,~ (p-1)!$ trong vòng lặp mà không cần lưu cả mảng.

## Bội số của $p$ { #multiplicity-of-p }

Nếu ta muốn tính hệ số nhị thức theo modulo $p$, ta còn cần biết thêm bội số (số mũ) của $p$ trong $n!$, tức là số lần $p$ xuất hiện trong phân tích thừa số nguyên tố của $n!$, hay số lần ta đã xóa thừa số $p$ khi tính giai thừa *đã chỉnh sửa*.

[Công thức Legendre](https://en.wikipedia.org/wiki/Legendre%27s_formula) cho phép ta tính giá trị này trong thời gian $O(\log_p n)$.
Công thức cho bội số $\nu_p$ là:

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

Công thức này có thể được chứng minh rất dễ dàng bằng cùng ý tưởng như ở các mục trước.
Loại bỏ tất cả các phần tử không chứa thừa số $p$.
Khi đó còn lại $\lfloor n/p \rfloor$ phần tử.
Nếu ta chia bỏ thừa số $p$ khỏi mỗi phần tử đó, ta thu được tích $1 \cdot 2 \cdots \lfloor n/p \rfloor = \lfloor n/p \rfloor !$, và một lần nữa ta lại có một công thức đệ quy.
