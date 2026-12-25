---
tags:
  - Translated
e_maxx_link: discrete_log
---

# Logarit rời rạc { #discrete-logarithm }

Logarit rời rạc (discrete logarithm) là số nguyên $x$ thỏa mãn phương trình

$$a^x \equiv b \pmod m$$

với các số nguyên $a$, $b$ và $m$ cho trước.

Logarit rời rạc không phải lúc nào cũng tồn tại; ví dụ phương trình $2^x \equiv 3 \pmod 7$ vô nghiệm. Không có điều kiện đơn giản nào để xác định liệu logarit rời rạc có tồn tại hay không.

Trong bài viết này, ta mô tả thuật toán **Baby-step giant-step** (bước nhỏ bước lớn), một thuật toán tính logarit rời rạc do Shanks đề xuất năm 1971, có độ phức tạp thời gian $O(\sqrt{m})$. Đây là thuật toán **gặp nhau ở giữa** (meet-in-the-middle) vì nó dùng kỹ thuật chia bài toán làm đôi.

## Thuật toán { #algorithm }

Xét phương trình:

$$a^x \equiv b \pmod m,$$

trong đó $a$ và $m$ nguyên tố cùng nhau.

Đặt $x = np - q$, với $n$ là một hằng số chọn trước (ta sẽ nói cách chọn $n$ ở sau). $p$ được gọi là **bước lớn** (giant step), vì tăng $p$ lên một đơn vị làm $x$ tăng lên $n$. Tương tự, $q$ được gọi là **bước nhỏ** (baby step).

Hiển nhiên mọi số $x$ trong nửa khoảng $[0; m)$ đều có thể biểu diễn dưới dạng này, với $p \in [1; \lceil \frac{m}{n} \rceil ]$ và $q \in [0; n]$.

Khi đó phương trình trở thành:

$$a^{np - q} \equiv b \pmod m.$$

Sử dụng tính chất $a$ và $m$ nguyên tố cùng nhau, ta thu được:

$$a^{np} \equiv ba^q \pmod m$$

Phương trình mới này có thể viết lại dưới dạng đơn giản hơn:

$$f_1(p) = f_2(q).$$

Bài toán này có thể giải bằng phương pháp gặp nhau ở giữa như sau:

* Tính $f_1$ với mọi đối số $p$ có thể. Sắp xếp mảng các cặp giá trị - đối số.
* Với mọi đối số $q$ có thể, tính $f_2$ rồi tìm $p$ tương ứng trong mảng đã sắp xếp bằng tìm kiếm nhị phân.

## Độ phức tạp { #complexity }

Ta có thể tính $f_1(p)$ trong $O(\log m)$ bằng [thuật toán lũy thừa nhị phân](binary-exp.md). Tương tự đối với $f_2(q)$.

Ở bước đầu tiên của thuật toán, ta cần tính $f_1$ cho mọi đối số $p$ có thể rồi sắp xếp các giá trị. Do đó, bước này có độ phức tạp:

$$O\left(\left\lceil \frac{m}{n} \right\rceil \left(\log m + \log \left\lceil \frac{m}{n} \right\rceil \right)\right) = O\left( \left\lceil \frac {m}{n} \right\rceil \log m\right)$$

Ở bước thứ hai của thuật toán, ta cần tính $f_2(q)$ cho mọi đối số $q$ có thể rồi tìm kiếm nhị phân trên mảng các giá trị của $f_1$, do đó bước này có độ phức tạp:

$$O\left(n \left(\log m + \log \frac{m}{n} \right) \right) = O\left(n \log m\right).$$

Bây giờ khi cộng hai độ phức tạp này lại, ta được $\log m$ nhân với tổng của $n$ và $m/n$, đạt giá trị nhỏ nhất khi $n = m/n$; nghĩa là để đạt hiệu năng tối ưu, $n$ nên được chọn sao cho:

$$n = \sqrt{m}.$$

Khi đó độ phức tạp của thuật toán trở thành:

$$O(\sqrt {m} \log m).$$

## Cài đặt { #implementation }

### Cài đặt đơn giản nhất { #the-simplest-implementation }

Trong đoạn mã sau, hàm `powmod` tính $a^b \pmod m$ và hàm `solve` tìm nghiệm phù hợp cho bài toán.
Nó trả về $-1$ nếu vô nghiệm và trả về một trong các nghiệm có thể nếu có nghiệm.

```cpp
int powmod(int a, int b, int m) {
    int res = 1;
    while (b > 0) {
        if (b & 1) {
            res = (res * 1ll * a) % m;
        }
        a = (a * 1ll * a) % m;
        b >>= 1;
    }
    return res;
}

int solve(int a, int b, int m) {
    a %= m, b %= m;
    int n = sqrt(m) + 1;
    map<int, int> vals;
    for (int p = 1; p <= n; ++p)
        vals[powmod(a, p * n, m)] = p;
    for (int q = 0; q <= n; ++q) {
        int cur = (powmod(a, q, m) * 1ll * b) % m;
        if (vals.count(cur)) {
            int ans = vals[cur] * n - q;
            return ans;
        }
    }
    return -1;
}
```

Trong đoạn mã này, ta dùng `map` của thư viện chuẩn C++ để lưu các giá trị của $f_1$.
Bên trong, `map` sử dụng cây đỏ - đen để lưu trữ giá trị.
Vì vậy đoạn mã này chậm hơn một chút so với dùng mảng rồi tìm kiếm nhị phân, nhưng dễ viết hơn nhiều.

Lưu ý rằng đoạn mã của ta giả định $0^0 = 1$, tức là sẽ trả về $0$ làm nghiệm cho phương trình $0^x \equiv 1 \pmod m$ và cũng là nghiệm cho $0^x \equiv 0 \pmod 1$.
Đây là quy ước thường dùng trong đại số, nhưng không phải được chấp nhận thống nhất ở mọi lĩnh vực.
Đôi khi $0^0$ đơn giản là không xác định.
Nếu không muốn dùng quy ước này, bạn cần xử lý riêng trường hợp $a=0$:

```cpp
    if (a == 0)
        return b == 0 ? 1 : -1;
```

Một điều nữa cần lưu ý là nếu có nhiều đối số $p$ cho cùng một giá trị $f_1$, ta chỉ lưu một đối số như vậy.
Cách này ổn trong trường hợp này vì ta chỉ cần trả về một nghiệm có thể.
Nếu cần trả về mọi nghiệm có thể, ta cần đổi `map<int, int>` thành, chẳng hạn, `map<int, vector<int>>`.
Và cũng cần sửa bước thứ hai cho phù hợp.

## Cài đặt cải tiến { #improved-implementation }

Một cải tiến có thể làm là bỏ đi phép lũy thừa nhị phân.
Điều này thực hiện được bằng cách giữ một biến nhân thêm với $a$ mỗi lần tăng $q$, và một biến nhân thêm với $a^n$ mỗi lần tăng $p$.
Với thay đổi này, độ phức tạp của thuật toán vẫn như cũ, nhưng lúc này thừa số $\log$ chỉ còn đến từ `map`.
Thay vì `map`, ta cũng có thể dùng bảng băm (`unordered_map` trong C++) với độ phức tạp trung bình $O(1)$ cho thao tác chèn và tìm kiếm.

Các bài toán thường yêu cầu tìm giá trị $x$ nhỏ nhất thỏa mãn phương trình.  
Ta có thể lấy tất cả nghiệm rồi chọn giá trị nhỏ nhất, hoặc rút gọn nghiệm đầu tiên tìm được bằng [định lý Euler](phi-function.md#application), nhưng ta cũng có thể khéo léo sắp xếp thứ tự tính giá trị để đảm bảo nghiệm đầu tiên tìm được chính là nghiệm nhỏ nhất.

```{.cpp file=discrete_log}
// Trả về x nhỏ nhất sao cho a ^ x % m = b % m, với a và m nguyên tố cùng nhau.
int solve(int a, int b, int m) {
    a %= m, b %= m;
    int n = sqrt(m) + 1;

    int an = 1;
    for (int i = 0; i < n; ++i)
        an = (an * 1ll * a) % m;

    unordered_map<int, int> vals;
    for (int q = 0, cur = b; q <= n; ++q) {
        vals[cur] = q;
        cur = (cur * 1ll * a) % m;
    }

    for (int p = 1, cur = 1; p <= n; ++p) {
        cur = (cur * 1ll * an) % m;
        if (vals.count(cur)) {
            int ans = n * p - vals[cur];
            return ans;
        }
    }
    return -1;
}
```

Độ phức tạp là $O(\sqrt{m})$ khi dùng `unordered_map`.

## Khi $a$ và $m$ không nguyên tố cùng nhau { #when-a-and-m-are-not-coprime data-toc-label='Khi a và m không nguyên tố cùng nhau' }
Đặt $g = \gcd(a, m)$ và $g > 1$. Rõ ràng với mọi $x \ge 1$, $a^x \bmod m$ luôn chia hết cho $g$.

Nếu $g \nmid b$, phương trình vô nghiệm đối với $x$.

Nếu $g \mid b$, đặt $a = g \alpha, b = g \beta, m = g \nu$.

$$
\begin{aligned}
a^x & \equiv b \mod m \\\
(g \alpha) a^{x - 1} & \equiv g \beta \mod g \nu \\\
\alpha a^{x-1} & \equiv \beta \mod \nu
\end{aligned}
$$

Thuật toán baby-step giant-step có thể dễ dàng mở rộng để giải phương trình $ka^{x} \equiv b \pmod m$ theo $x$.

```{.cpp file=discrete_log_extended}
// Trả về x nhỏ nhất sao cho a ^ x % m = b % m.
int solve(int a, int b, int m) {
    a %= m, b %= m;
    int k = 1, add = 0, g;
    while ((g = gcd(a, m)) > 1) {
        if (b == k)
            return add;
        if (b % g)
            return -1;
        b /= g, m /= g, ++add;
        k = (k * 1ll * a / g) % m;
    }

    int n = sqrt(m) + 1;
    int an = 1;
    for (int i = 0; i < n; ++i)
        an = (an * 1ll * a) % m;

    unordered_map<int, int> vals;
    for (int q = 0, cur = b; q <= n; ++q) {
        vals[cur] = q;
        cur = (cur * 1ll * a) % m;
    }

    for (int p = 1, cur = k; p <= n; ++p) {
        cur = (cur * 1ll * an) % m;
        if (vals.count(cur)) {
            int ans = n * p - vals[cur] + add;
            return ans;
        }
    }
    return -1;
}
```

Độ phức tạp thời gian vẫn là $O(\sqrt{m})$ như trước vì bước rút gọn ban đầu để $a$ và $m$ nguyên tố cùng nhau được thực hiện trong $O(\log^2 m)$.

## Bài tập luyện tập { #practice-problems }
* [Spoj - Power Modulo Inverted](http://www.spoj.com/problems/MOD/)
* [Topcoder - SplittingFoxes3](https://community.topcoder.com/stat?c=problem_statement&pm=14386&rd=16801)
* [CodeChef - Inverse of a Function](https://www.codechef.com/problems/INVXOR/)
* [Hard Equation](https://codeforces.com/gym/101853/problem/G) (giả sử $0^0$ không xác định)
* [CodeChef - Chef and Modular Sequence](https://www.codechef.com/problems/CHEFMOD)

## Tài liệu tham khảo { #references }
* [Wikipedia - Baby-step giant-step](https://en.wikipedia.org/wiki/Baby-step_giant-step)
* [Answer by Zander on Mathematics StackExchange](https://math.stackexchange.com/a/133054)
