---
tags:
  - Translated
e_maxx_link: euclid_algorithm
---

# Thuật toán Euclid để tính ước chung lớn nhất (Euclidean algorithm for computing the greatest common divisor) {: #euclidean-algorithm-gcd}

Cho hai số nguyên không âm $a$ và $b$, nhiệm vụ là tìm **GCD** (ước chung lớn nhất) của chúng, tức số nguyên lớn nhất chia hết cả $a$ và $b$. Ký hiệu thường dùng là $\gcd(a,b)$, được định nghĩa về mặt toán học như sau:

$$\gcd(a, b) = \max \{k > 0 : (k \mid a) \text{ và } (k \mid b) \}$$

Ở đây, ký hiệu "$\mid$" biểu thị quan hệ chia hết; chẳng hạn, "$k \mid a$" có nghĩa là $k$ chia hết $a$.

Nếu một số bằng 0 và số còn lại khác 0, GCD của chúng chính là số khác 0. Khi cả hai cùng bằng 0, GCD không được xác định theo nghĩa thông thường; tuy nhiên, ta quy ước $\gcd(0,0)=0$ để phép GCD có tính kết hợp. Nhờ đó, quy tắc tính toán rất đơn giản: nếu một trong hai số bằng 0, kết quả là số còn lại.

Thuật toán Euclid tìm GCD của hai số $a$ và $b$ trong $O(\log \min(a,b))$. Vì GCD có **tính kết hợp**, ta có thể mở rộng cho nhiều số: $\gcd(a,b,c)=\gcd(a,\gcd(b,c))$, và tiếp tục tương tự.

Thuật toán được trình bày trong tác phẩm *Elements* của Euclid vào khoảng năm 300 trước Công nguyên, dù có thể nó đã xuất hiện từ trước đó.

## Thuật toán (Algorithm) {: #algorithm}

Phiên bản ban đầu của thuật toán Euclid thực hiện phép trừ: liên tục lấy số nhỏ trừ khỏi số lớn cho đến khi một trong hai số bằng 0. Thật vậy, nếu $g$ chia hết cho cả $a$ và $b$, thì $g$ cũng chia hết cho $a-b$. Ngược lại, nếu $g$ chia hết cho $a-b$ và $b$, thì $g$ cũng chia hết cho $a=b+(a-b)$. Vì vậy, tập hợp ước chung của $(a,b)$ và $(b,a-b)$ là như nhau.

Ta nhận thấy $a$ vẫn là số lớn hơn cho đến khi trừ $b$ khỏi nó ít nhất $\left\lfloor\frac{a}{b}\right\rfloor$ lần. Để tăng tốc, thay vì trừ từng lần, ta gộp các phép trừ thành phép chia lấy dư:

$$a-\left\lfloor\frac{a}{b}\right\rfloor b = a \bmod b.$$

Do đó, thuật toán có thể viết gọn thành:

$$\gcd(a, b) = \begin{cases}a,&\text{nếu }b = 0 \\ \gcd(b, a \bmod b),&\text{ngược lại.}\end{cases}$$

## Cài đặt (Implementation) {: #implementation}

```cpp
int gcd (int a, int b) {
    if (b == 0)
        return a;
    else
        return gcd (b, a % b);
}
```

Có thể viết ngắn hơn bằng toán tử ba ngôi của C++:

```cpp
int gcd (int a, int b) {
    return b ? gcd (b, a % b) : a;
}
```

Phiên bản lặp, không sử dụng đệ quy:

```cpp
int gcd (int a, int b) {
    while (b) {
        a %= b;
        swap(a, b);
    }
    return a;
}
```

Từ C++17, hàm `gcd` đã có sẵn trong thư viện chuẩn tại [cppreference](https://en.cppreference.com/w/cpp/numeric/gcd).

## Độ phức tạp thời gian (Time Complexity) {: #time-complexity}

Định lý Lamé thiết lập mối liên hệ thú vị giữa số bước của thuật toán Euclid và dãy Fibonacci:

Nếu $a>b\geq 1$ và $b<F_n$ với một chỉ số $n$, thuật toán Euclid thực hiện không quá $n-2$ lời gọi đệ quy.

Cận này là chặt. Khi $a=F_n$ và $b=F_{n-1}$, thuật toán thực hiện chính xác $n-2$ lời gọi đệ quy. Nói cách khác, hai số Fibonacci liên tiếp tạo ra trường hợp xấu nhất.

Do các số Fibonacci tăng theo cấp số nhân, số bước của thuật toán là $O(\log\min(a,b))$.

Ta cũng có thể ước lượng theo cách khác: với $a\geq b$, số dư $a\bmod b$ nhỏ hơn ít nhất một nửa so với $a$. Vì vậy, số lớn hơn giảm ít nhất một nửa sau mỗi bước. Khi tính GCD của dãy $a_1,\ldots,a_n$ với mọi $a_i\leq C$, tổng thời gian có thể được chặn bởi $O(n+\log C)$ thay vì $O(n\log C)$: mỗi bước không tầm thường làm GCD đang xét giảm ít nhất hai lần.

## Bội chung nhỏ nhất (Least common multiple) {: #least-common-multiple}

Bội chung nhỏ nhất, thường ký hiệu **LCM**, có thể tính thông qua GCD:

$$\text{lcm}(a, b) = \frac{a \cdot b}{\gcd(a, b)}$$

Vì thế, LCM có cùng độ phức tạp thời gian với thuật toán Euclid. Để hạn chế nguy cơ tràn số nguyên, nên chia $a$ cho GCD trước khi nhân với $b$:

```cpp
int lcm (int a, int b) {
    return a / gcd(a, b) * b;
}
```

## GCD nhị phân (Binary GCD) {: #binary-gcd}

GCD nhị phân là một biến thể tối ưu của thuật toán Euclid. Phép chia lấy dư thường chậm hơn các phép toán cơ bản như cộng, trừ hoặc thao tác bit. Ta có thể tránh phép modulo bằng các tính chất sau:

- Nếu cả hai số đều chẵn, đưa thừa số 2 ra ngoài: $\gcd(2a,2b)=2\gcd(a,b)$.
- Nếu một số chẵn, số kia lẻ, có thể bỏ thừa số 2 khỏi số chẵn: $\gcd(2a,b)=\gcd(a,b)$ khi $b$ lẻ.
- Nếu cả hai số đều lẻ, phép trừ không làm thay đổi GCD: $\gcd(a,b)=\gcd(b,a-b)$.

Kết hợp các tính chất trên với một số hàm thao tác bit của GCC, ta có cài đặt sau:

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

Tối ưu hóa này thường không cần thiết, vì nhiều ngôn ngữ đã cung cấp hàm GCD trong thư viện chuẩn. Ví dụ, C++17 có `std::gcd` trong header `numeric`.

## Bài tập luyện tập {: #practice-problems}

- [CSAcademy - Greatest Common Divisor](https://csacademy.com/contest/archive/task/gcd/)
- [Codeforces 1916B - Two Divisors](https://codeforces.com/contest/1916/problem/B)
