---
tags:
  - Translated
e_maxx_link: discrete_log
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/discrete-log.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Logarit rời rạc

Logarit rời rạc là số nguyên $x$ thỏa mãn phương trình

$$a^x \equiv b \pmod m$$

với các số nguyên $a$, $b$ và $m$ đã cho.

Logarit rời rạc không phải lúc nào cũng tồn tại; chẳng hạn, phương trình $2^x \equiv 3 \pmod 7$ vô nghiệm.
Không có điều kiện đơn giản nào để xác định liệu logarit rời rạc có tồn tại hay không.

Bài viết này trình bày thuật toán **baby-step giant-step** do Shanks đề xuất năm 1971 để tính logarit rời rạc, với độ phức tạp thời gian $O(\sqrt{m})$.
Đây là thuật toán **gặp nhau ở giữa** (*meet-in-the-middle*), vì nó chia bài toán thành hai nửa.

## Thuật toán

Xét phương trình:

$$a^x \equiv b \pmod m,$$

trong đó $a$ và $m$ nguyên tố cùng nhau.

Đặt $x = np - q$, trong đó $n$ là một hằng số được chọn trước (ta sẽ trình bày cách chọn $n$ sau).
$p$ được gọi là **bước lớn** (*giant step*), vì tăng $p$ thêm $1$ sẽ làm $x$ tăng thêm $n$.
Tương tự, $q$ được gọi là **bước nhỏ** (*baby step*).

Hiển nhiên, mọi số $x$ trong đoạn $[0; m)$ đều có thể biểu diễn theo dạng này, với $p \in [1; \lceil \frac{m}{n} \rceil]$ và $q \in [0; n]$.

Khi đó, phương trình trở thành:

$$a^{np - q} \equiv b \pmod m.$$

Vì $a$ và $m$ nguyên tố cùng nhau, ta suy ra:

$$a^{np} \equiv ba^q \pmod m$$

Phương trình mới có thể viết gọn thành:

$$f_1(p) = f_2(q).$$

Có thể giải bài toán này bằng phương pháp gặp nhau ở giữa như sau:

* Tính $f_1$ với mọi giá trị $p$ có thể có, rồi sắp xếp mảng các cặp giá trị–đối số.
* Với mọi giá trị $q$ có thể có, tính $f_2$ rồi dùng tìm kiếm nhị phân trên mảng đã sắp xếp để tìm $p$ tương ứng.

## Độ phức tạp

Có thể tính $f_1(p)$ trong $O(\log m)$ bằng [thuật toán lũy thừa nhị phân](binary-exp.md); tương tự với $f_2(q)$.

Ở bước thứ nhất, ta cần tính $f_1$ cho mọi giá trị $p$ có thể có rồi sắp xếp các giá trị.
Do đó, độ phức tạp của bước này là:

$$O\left(\left\lceil \frac{m}{n} \right\rceil \left(\log m + \log \left\lceil \frac{m}{n} \right\rceil \right)\right) = O\left( \left\lceil \frac {m}{n} \right\rceil \log m\right)$$

Ở bước thứ hai, ta tính $f_2(q)$ cho mọi giá trị $q$ có thể có rồi tìm kiếm nhị phân trong mảng các giá trị $f_1$.
Độ phức tạp của bước này là:

$$O\left(n \left(\log m + \log \frac{m}{n} \right) \right) = O\left(n \log m\right).$$

Cộng hai độ phức tạp trên, ta được $\log m$ nhân với tổng của $n$ và $m/n$.
Tổng này nhỏ nhất khi $n = m/n$; do đó, để đạt hiệu năng tối ưu, ta chọn:

$$n = \sqrt{m}.$$

Khi đó, độ phức tạp của thuật toán là:

$$O(\sqrt {m} \log m).$$

## Cài đặt

### Cài đặt đơn giản nhất

Trong mã dưới đây, hàm `powmod` tính $a^b \pmod m$, còn hàm `solve` tìm một nghiệm hợp lệ.
Hàm trả về $-1$ nếu phương trình vô nghiệm; nếu có nghiệm, hàm trả về một trong các nghiệm đó.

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

Trong mã này, ta dùng `map` của thư viện chuẩn C++ để lưu giá trị của $f_1$.
`map` dùng cây đỏ–đen để lưu các giá trị.
Vì vậy, mã này chậm hơn một chút so với cách dùng mảng rồi tìm kiếm nhị phân, nhưng dễ viết hơn nhiều.

Lưu ý rằng mã giả định $0^0 = 1$.
Tức là, mã sẽ trả về $0$ làm nghiệm của phương trình $0^x \equiv 1 \pmod m$ và cả phương trình $0^x \equiv 0 \pmod 1$.
Đây là quy ước thường dùng trong đại số, nhưng không được chấp nhận thống nhất trong mọi lĩnh vực.
Đôi khi $0^0$ được xem là không xác định.
Nếu không muốn dùng quy ước này, cần xử lý riêng trường hợp $a=0$:

```cpp
    if (a == 0)
        return b == 0 ? 1 : -1;
```

Một điểm khác cần lưu ý: nếu có nhiều giá trị $p$ ánh xạ đến cùng một giá trị $f_1$, ta chỉ lưu một trong các giá trị đó.
Điều này phù hợp ở đây vì ta chỉ cần trả về một nghiệm bất kỳ.
Nếu cần trả về tất cả nghiệm, cần đổi `map<int, int>` thành, chẳng hạn, `map<int, vector<int>>`.
Đồng thời, cũng cần thay đổi bước thứ hai cho phù hợp.

## Cài đặt cải tiến

Có thể cải tiến thuật toán bằng cách loại bỏ lũy thừa nhị phân.
Ta duy trì một biến được nhân với $a$ mỗi khi tăng $q$, và một biến được nhân với $a^n$ mỗi khi tăng $p$.
Độ phức tạp vẫn giữ nguyên, nhưng thừa số $\log$ lúc này chỉ đến từ `map`.
Thay cho `map`, cũng có thể dùng bảng băm (`unordered_map` trong C++), có độ phức tạp trung bình $O(1)$ cho thao tác chèn và tìm kiếm.

Các bài toán thường yêu cầu tìm $x$ nhỏ nhất thỏa mãn phương trình.
Có thể tìm mọi nghiệm rồi lấy giá trị nhỏ nhất, hoặc rút gọn nghiệm đầu tiên tìm được bằng [định lý Euler](phi-function.md#application).
Tuy nhiên, ta có thể chọn thứ tự tính các giá trị một cách khéo léo để bảo đảm nghiệm tìm được đầu tiên là nhỏ nhất.

```{.cpp file=discrete_log}
// Returns minimum x for which a ^ x % m = b % m, a and m are coprime.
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

Với `unordered_map`, độ phức tạp là $O(\sqrt{m})$.

## Khi $a$ và $m$ không nguyên tố cùng nhau { data-toc-label='Khi a và m không nguyên tố cùng nhau' }

Đặt $g = \gcd(a, m)$, với $g > 1$.
Hiển nhiên, với mọi $x \ge 1$, $a^x \bmod m$ đều chia hết cho $g$.

Nếu $g \nmid b$, phương trình không có nghiệm $x$.

Nếu $g \mid b$, đặt $a = g \alpha, b = g \beta, m = g \nu$.

$$
\begin{aligned}
a^x & \equiv b \mod m \\\
(g \alpha) a^{x - 1} & \equiv g \beta \mod g \nu \\\
\alpha a^{x-1} & \equiv \beta \mod \nu
\end{aligned}
$$

Có thể mở rộng thuật toán baby-step giant-step để giải phương trình $ka^{x} \equiv b \pmod m$ theo $x$:

```{.cpp file=discrete_log_extended}
// Returns minimum x for which a ^ x % m = b % m.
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

Độ phức tạp thời gian vẫn là $O(\sqrt{m})$ như trước, vì bước rút gọn ban đầu để đưa $a$ và $m$ về nguyên tố cùng nhau có độ phức tạp $O(\log^2 m)$.

## Bài tập thực hành

* [Spoj - Power Modulo Inverted](http://www.spoj.com/problems/MOD/)
* [Topcoder - SplittingFoxes3](https://community.topcoder.com/stat?c=problem_statement&pm=14386&rd=16801)
* [CodeChef - Inverse of a Function](https://www.codechef.com/problems/INVXOR/)
* [Hard Equation](https://codeforces.com/gym/101853/problem/G) (giả sử $0^0$ không xác định)
* [CodeChef - Chef and Modular Sequence](https://www.codechef.com/problems/CHEFMOD)

## Tài liệu tham khảo

* [Wikipedia - Baby-step giant-step](https://en.wikipedia.org/wiki/Baby-step_giant-step)
* [Câu trả lời của Zander trên Mathematics StackExchange](https://math.stackexchange.com/a/133054)
