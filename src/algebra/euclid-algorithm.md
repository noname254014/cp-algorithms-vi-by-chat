---
tags:
  - Translated
e_maxx_link: euclid_algorithm
---

# Thuật toán Euclid tìm ước chung lớn nhất { #euclidean-algorithm-for-computing-the-greatest-common-divisor }

Cho hai số nguyên không âm $a$ và $b$, ta cần tìm **GCD** (ước chung lớn nhất) của chúng, tức là số lớn nhất là ước của cả $a$ và $b$.
Nó thường được ký hiệu là $\gcd(a, b)$. Về mặt toán học, nó được định nghĩa như sau:

$$\gcd(a, b) = \max \{k > 0 : (k \mid a) \text{ và } (k \mid b) \}$$

(ở đây ký hiệu "$\mid$" chỉ quan hệ chia hết, tức là "$k \mid a$" nghĩa là "$a$ chia hết cho $k$")

Khi một trong hai số bằng không, còn số kia khác không, ước chung lớn nhất của chúng, theo định nghĩa, là số còn lại. Khi cả hai số đều bằng không, ước chung lớn nhất của chúng không xác định (nó có thể là một số lớn tùy ý), nhưng để thuận tiện, ta cũng định nghĩa nó bằng không nhằm giữ tính kết hợp của $\gcd$. Từ đó ta có một quy tắc đơn giản: nếu một trong hai số bằng không, ước chung lớn nhất là số còn lại.

Thuật toán Euclid, được trình bày bên dưới, cho phép tìm ước chung lớn nhất của hai số $a$ và $b$ trong $O(\log \min(a, b))$. Vì hàm này có tính **kết hợp**, để tìm GCD của **nhiều hơn hai số**, ta có thể tính $\gcd(a, b, c) = \gcd(a, \gcd(b, c))$ và cứ tiếp tục như vậy.

Thuật toán được mô tả lần đầu trong bộ "Cơ sở" (Elements) của Euclid (khoảng năm 300 trước Công nguyên), nhưng có thể nó còn có nguồn gốc sớm hơn.

## Thuật toán { #algorithm }

Ban đầu, thuật toán Euclid được phát biểu như sau: lấy số lớn trừ đi số nhỏ cho đến khi một trong hai số bằng không. Thật vậy, nếu $g$ là ước của $a$ và $b$, thì nó cũng là ước của $a-b$. Ngược lại, nếu $g$ là ước của $a-b$ và $b$, thì nó cũng là ước của $a = b + (a-b)$, nghĩa là tập các ước chung của $\{a, b\}$ và của $\{b,a-b\}$ trùng nhau.

Lưu ý rằng $a$ vẫn là số lớn hơn cho đến khi $b$ được trừ khỏi nó ít nhất $\left\lfloor\frac{a}{b}\right\rfloor$ lần. Do đó, để tăng tốc, ta thay $a-b$ bằng $a-\left\lfloor\frac{a}{b}\right\rfloor b = a \bmod b$. Khi đó thuật toán được phát biểu cực kỳ đơn giản:

$$\gcd(a, b) = \begin{cases}a,&\text{nếu }b = 0 \\ \gcd(b, a \bmod b),&\text{ngược lại.}\end{cases}$$

## Cài đặt { #implementation }

```cpp
int gcd (int a, int b) {
    if (b == 0)
        return a;
    else
        return gcd (b, a % b);
}
```

Dùng toán tử ba ngôi của C++, ta có thể viết nó trên một dòng.

```cpp
int gcd (int a, int b) {
    return b ? gcd (b, a % b) : a;
}
```

Và cuối cùng, đây là cách cài đặt không đệ quy:

```cpp
int gcd (int a, int b) {
    while (b) {
        a %= b;
        swap(a, b);
    }
    return a;
}
```

Lưu ý rằng từ C++17, `gcd` đã được cài đặt sẵn dưới dạng [hàm chuẩn](https://en.cppreference.com/w/cpp/numeric/gcd) trong C++.

## Độ phức tạp thời gian { #time-complexity }

Thời gian chạy của thuật toán được ước lượng bằng định lý Lamé, định lý thiết lập một mối liên hệ bất ngờ giữa thuật toán Euclid và dãy Fibonacci:

Nếu $a > b \geq 1$ và $b < F_n$ với một số $n$ nào đó, thuật toán Euclid thực hiện nhiều nhất $n-2$ lời gọi đệ quy.

Hơn nữa, có thể chứng minh rằng cận trên trong định lý này là tối ưu. Khi $a = F_n$ và $b = F_{n-1}$, $gcd(a, b)$ sẽ thực hiện đúng $n-2$ lời gọi đệ quy. Nói cách khác, các số Fibonacci liên tiếp là đầu vào xấu nhất cho thuật toán Euclid.

Vì các số Fibonacci tăng theo cấp số mũ, ta suy ra thuật toán Euclid chạy trong $O(\log \min(a, b))$.

Một cách khác để ước lượng độ phức tạp là nhận thấy rằng khi $a \geq b$, $a \bmod b$ nhỏ hơn $a$ ít nhất $2$ lần, nên số lớn hơn bị giảm ít nhất một nửa sau mỗi lần lặp của thuật toán. Áp dụng lập luận này cho trường hợp tính GCD của tập các số $a_1,\dots,a_n \leq C$, ta cũng ước lượng được tổng thời gian chạy là $O(n + \log C)$, thay vì $O(n \log C)$, vì mỗi lần lặp không tầm thường của thuật toán làm ứng viên GCD hiện tại giảm đi ít nhất $2$ lần.

## Bội chung nhỏ nhất { #least-common-multiple }

Việc tính bội chung nhỏ nhất (thường ký hiệu là **LCM**) có thể quy về tính GCD bằng công thức đơn giản sau:

$$\text{lcm}(a, b) = \frac{a \cdot b}{\gcd(a, b)}$$

Do đó, có thể tính LCM bằng thuật toán Euclid với cùng độ phức tạp thời gian:

Dưới đây là một cách cài đặt khả dĩ, khéo léo tránh tràn số nguyên bằng cách chia $a$ cho GCD trước:

```cpp
int lcm (int a, int b) {
    return a / gcd(a, b) * b;
}
```

## GCD nhị phân { #binary-gcd }

Thuật toán GCD nhị phân là một phiên bản tối ưu của thuật toán Euclid thông thường.

Phần chậm của thuật toán thông thường là các phép lấy modulo. Phép modulo, dù ta coi là $O(1)$, chậm hơn nhiều so với các phép toán đơn giản như cộng, trừ hay phép toán trên bit.
Vì vậy, tốt hơn là tránh chúng.

Hóa ra, ta có thể thiết kế một thuật toán GCD nhanh mà không cần phép modulo.
Nó dựa trên vài tính chất:

  - Nếu cả hai số đều chẵn, ta có thể đưa thừa số 2 chung của cả hai ra ngoài và tính GCD của các số còn lại: $\gcd(2a, 2b) = 2 \gcd(a, b)$.
  - Nếu một trong hai số chẵn và số kia lẻ, ta có thể bỏ thừa số 2 khỏi số chẵn: $\gcd(2a, b) = \gcd(a, b)$ nếu $b$ lẻ.
  - Nếu cả hai số đều lẻ, việc lấy số này trừ số kia không làm thay đổi GCD: $\gcd(a, b) = \gcd(b, a-b)$

Chỉ dùng các tính chất này, cùng vài hàm xử lý bit nhanh của GCC, ta có thể cài đặt một phiên bản nhanh:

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

Lưu ý rằng thường không cần đến tối ưu kiểu này, và hầu hết ngôn ngữ lập trình đã có sẵn hàm GCD trong thư viện chuẩn.
Ví dụ, C++17 có hàm `std::gcd` trong header `numeric`.

## Bài tập luyện tập { #practice-problems }

- [CSAcademy - Greatest Common Divisor](https://csacademy.com/contest/archive/task/gcd/)
- [Codeforces 1916B - Two Divisors](https://codeforces.com/contest/1916/problem/B)
