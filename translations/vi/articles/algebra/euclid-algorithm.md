---
tags:
  - Translated
e_maxx_link: euclid_algorithm
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/euclid-algorithm.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Thuật toán Euclid tính ước chung lớn nhất

Cho hai số nguyên không âm $a$ và $b$. Ta cần tìm **ước chung lớn nhất (GCD)** của chúng, tức số lớn nhất chia hết cả $a$ lẫn $b$. GCD thường được ký hiệu là $\gcd(a, b)$ và được định nghĩa bằng công thức:

$$\gcd(a, b) = \max \{k > 0 : (k \mid a) \text{ and } (k \mid b) \}$$

(Ở đây, ký hiệu "$\mid$" chỉ quan hệ chia hết; chẳng hạn, "$k \mid a$" nghĩa là "$a$ chia hết cho $k$".)

Nếu một trong hai số bằng 0 còn số kia khác 0, theo định nghĩa GCD của chúng bằng số khác 0. Nếu cả hai đều bằng 0, GCD không xác định (nó có thể là một số lớn tùy ý), nhưng ta quy ước GCD bằng 0 để giữ tính kết hợp của $\gcd$. Do đó, quy tắc đơn giản là: nếu một số bằng 0 thì GCD bằng số còn lại.

Thuật toán Euclid dưới đây tìm GCD của hai số $a$ và $b$ trong $O(\log \min(a, b))$. Vì hàm này **có tính kết hợp**, để tìm GCD của **nhiều hơn hai số**, ta có thể tính lần lượt $\gcd(a, b, c) = \gcd(a, \gcd(b, c))$ và tiếp tục tương tự.

Thuật toán lần đầu được mô tả trong tác phẩm *Cơ sở* của Euclid (khoảng năm 300 TCN), nhưng có thể nó đã xuất hiện từ trước đó.

## Thuật toán

Ban đầu, thuật toán Euclid được phát biểu như sau: lấy số nhỏ hơn trừ khỏi số lớn hơn cho đến khi một trong hai số bằng 0. Thật vậy, nếu $g$ chia hết cả $a$ và $b$ thì $g$ cũng chia hết $a-b$. Ngược lại, nếu $g$ chia hết $a-b$ và $b$, thì $g$ cũng chia hết $a = b + (a-b)$. Vì vậy, tập các ước chung của $\{a, b\}$ và $\{b,a-b\}$ là như nhau.

Lưu ý rằng $a$ vẫn là số lớn hơn cho đến khi ta trừ $b$ khỏi nó ít nhất $\left\lfloor\frac{a}{b}\right\rfloor$ lần. Để tăng tốc, thay phép trừ $a-b$ bằng $a-\left\lfloor\frac{a}{b}\right\rfloor b = a \bmod b$. Khi đó, thuật toán có dạng rất đơn giản:

$$\gcd(a, b) = \begin{cases}a,&\text{if }b = 0 \\ \gcd(b, a \bmod b),&\text{otherwise.}\end{cases}$$

## Cài đặt

```cpp
int gcd (int a, int b) {
    if (b == 0)
        return a;
    else
        return gcd (b, a % b);
}
```

Dùng toán tử ba ngôi trong C++, ta có thể viết gọn trên một dòng:

```cpp
int gcd (int a, int b) {
    return b ? gcd (b, a % b) : a;
}
```

Cuối cùng là phiên bản không đệ quy:

```cpp
int gcd (int a, int b) {
    while (b) {
        a %= b;
        swap(a, b);
    }
    return a;
}
```

Lưu ý, từ C++17, `gcd` đã được cài đặt thành [hàm chuẩn](https://en.cppreference.com/w/cpp/numeric/gcd) trong C++.

## Độ phức tạp thời gian

Định lý Lamé dùng để ước lượng thời gian chạy của thuật toán và chỉ ra mối liên hệ bất ngờ giữa thuật toán Euclid với dãy Fibonacci:

Nếu $a > b \geq 1$ và $b < F_n$ với một giá trị $n$ nào đó, thuật toán Euclid thực hiện nhiều nhất $n-2$ lời gọi đệ quy.

Hơn nữa, có thể chứng minh cận trên này là tối ưu. Khi $a = F_n$ và $b = F_{n-1}$, $\gcd(a, b)$ thực hiện đúng $n-2$ lời gọi đệ quy. Nói cách khác, hai số Fibonacci liên tiếp là đầu vào khiến thuật toán Euclid chạy lâu nhất.

Vì các số Fibonacci tăng theo hàm mũ, thuật toán Euclid có thời gian chạy $O(\log \min(a, b))$.

Một cách khác để ước lượng độ phức tạp là nhận thấy rằng khi $a \geq b$, giá trị $a \bmod b$ nhỏ hơn $a$ ít nhất hai lần. Vì vậy, ở mỗi vòng lặp, số lớn hơn giảm ít nhất còn một nửa. Áp dụng lập luận này khi tính GCD của tập số $a_1,\dots,a_n \leq C$, ta có thể ước lượng tổng thời gian chạy là $O(n + \log C)$ thay vì $O(n \log C)$, vì mỗi bước lặp không tầm thường giảm ứng viên GCD hiện tại ít nhất hai lần.

## Bội chung nhỏ nhất

Có thể quy việc tính bội chung nhỏ nhất (thường ký hiệu **LCM**) về tính GCD bằng công thức:

$$\text{lcm}(a, b) = \frac{a \cdot b}{\gcd(a, b)}$$

Vì vậy, có thể tính LCM bằng thuật toán Euclid với cùng độ phức tạp thời gian. Cách cài đặt sau chia $a$ cho GCD trước để khéo léo tránh tràn số nguyên:

```cpp
int lcm (int a, int b) {
    return a / gcd(a, b) * b;
}
```

## GCD nhị phân

Thuật toán GCD nhị phân là một cách tối ưu hóa thuật toán Euclid thông thường.

Phần chậm của thuật toán thông thường là các phép modulo. Dù có độ phức tạp $O(1)$, phép modulo chậm hơn nhiều so với các phép toán đơn giản như cộng, trừ hoặc thao tác bit. Vì vậy, tốt hơn hết là tránh dùng chúng.

Ta có thể xây dựng một thuật toán GCD nhanh không dùng phép modulo, dựa trên một số tính chất:

  - Nếu cả hai số đều chẵn, ta có thể đặt thừa số 2 chung ra ngoài rồi tính GCD của hai số còn lại: $\gcd(2a, 2b) = 2 \gcd(a, b)$.
  - Nếu một số chẵn, số kia lẻ, ta có thể bỏ thừa số 2 khỏi số chẵn: $\gcd(2a, b) = \gcd(a, b)$ khi $b$ lẻ.
  - Nếu cả hai số đều lẻ, lấy số này trừ số kia không làm thay đổi GCD: $\gcd(a, b) = \gcd(b, a-b)$.

Chỉ dùng các tính chất này cùng một số hàm thao tác bit nhanh của GCC, ta có thể cài đặt phiên bản nhanh như sau:

```cpp
int gcd(int a, int b) {
    if (!a || !b)
        return a | b;
    unsigned shift = __builtin_ctz(a | b);
    a >>= __builtin_ctz(a);
    do {
        b >>= __builtin_ctz(b);
        if (a > b)
            swap(a, b);
        b -= a;
    } while (b);
    return a << shift;
}
```

Thông thường, không cần tối ưu hóa theo cách này; hầu hết ngôn ngữ lập trình đã có hàm GCD trong thư viện chuẩn. Chẳng hạn, C++17 có hàm `std::gcd` trong header `numeric`.

## Bài tập thực hành

- [CSAcademy - Greatest Common Divisor](https://csacademy.com/contest/archive/task/gcd/)
- [Codeforces 1916B - Two Divisors](https://codeforces.com/contest/1916/problem/B)
