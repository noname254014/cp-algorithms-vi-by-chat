---
tags:
  - Translated
e_maxx_link: diofant_2_equation
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/linear-diophantine-equation.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Phương trình Diophantine tuyến tính

Phương trình Diophantine tuyến tính (hai ẩn) là phương trình có dạng tổng quát:

$$ax + by = c$$

Trong đó $a$, $b$, $c$ là các số nguyên đã cho, còn $x$, $y$ là các số nguyên cần tìm.

Bài viết này xét một số bài toán kinh điển về những phương trình như vậy:

* tìm một nghiệm
* tìm tất cả nghiệm
* đếm số nghiệm và liệt kê nghiệm trong một khoảng cho trước
* tìm nghiệm có tổng $x + y$ nhỏ nhất

## Trường hợp suy biến

Trường hợp suy biến cần xử lý là $a = b = 0$. Dễ thấy phương trình hoặc không có nghiệm, hoặc có vô số nghiệm, tùy theo $c$ có bằng $0$ hay không. Trong phần còn lại của bài viết, ta bỏ qua trường hợp này.

## Lời giải giải tích

Khi $a \neq 0$ và $b \neq 0$, phương trình $ax+by=c$ có thể được viết tương đương dưới một trong hai dạng:

\begin{align}
ax &\equiv c \pmod b \\
by &\equiv c \pmod a
\end{align}

Không mất tính tổng quát, giả sử $b \neq 0$ và xét đồng dư thứ nhất. Khi $a$ và $b$ nguyên tố cùng nhau, nghiệm của đồng dư là

$$x \equiv ca^{-1} \pmod b,$$

trong đó $a^{-1}$ là [nghịch đảo modulo](module-inverse.md) của $a$ theo modulo $b$.

Khi $a$ và $b$ không nguyên tố cùng nhau, với mọi số nguyên $x$, các giá trị $ax$ modulo $b$ đều chia hết cho $g=\gcd(a, b)$. Vì vậy, nghiệm chỉ tồn tại nếu $c$ chia hết cho $g$. Khi điều kiện này được thỏa mãn, ta có thể chia phương trình cho $g$ để tìm một nghiệm:

$$(a/g) x \equiv (c/g) \pmod{b/g}.$$

Theo định nghĩa của $g$, hai số $a/g$ và $b/g$ nguyên tố cùng nhau, nên nghiệm được xác định tường minh như sau:

$$\begin{cases}
x \equiv (c/g)(a/g)^{-1}\pmod{b/g},\\
y = \frac{c-ax}{b}.
\end{cases}$$

## Lời giải bằng thuật toán

**Bổ đề Bézout** (còn gọi là đẳng thức Bézout) là kết quả hữu ích để hiểu lời giải dưới đây.

> Cho $g = \gcd(a,b)$. Khi đó tồn tại các số nguyên $x,y$ sao cho $ax + by = g$.
>
> Hơn nữa, $g$ là số nguyên dương nhỏ nhất có thể biểu diễn dưới dạng $ax + by$; mọi số nguyên có dạng $ax + by$ đều là bội của $g$.

Để tìm một nghiệm của phương trình Diophantine hai ẩn, ta có thể dùng [thuật toán Euclid mở rộng](extended-euclid-algorithm.md). Trước hết, giả sử $a$ và $b$ không âm. Khi áp dụng thuật toán Euclid mở rộng cho $a$ và $b$, ta tìm được ước chung lớn nhất $g$ cùng hai số $x_g$ và $y_g$ thỏa mãn:

$$a x_g + b y_g = g$$

Nếu $c$ chia hết cho $g = \gcd(a, b)$ thì phương trình Diophantine đã cho có nghiệm; nếu không thì phương trình vô nghiệm. Điều này đúng vì mọi tổ hợp tuyến tính của hai số đều chia hết cho ước chung của chúng.

Giả sử $c$ chia hết cho $g$. Khi đó:

$$a \cdot x_g \cdot \frac{c}{g} + b \cdot y_g \cdot \frac{c}{g} = c$$

Do đó, một nghiệm của phương trình Diophantine là:

$$x_0 = x_g \cdot \frac{c}{g},$$

$$y_0 = y_g \cdot \frac{c}{g}.$$

Ý tưởng trên vẫn áp dụng được khi $a$, $b$ hoặc cả hai âm. Khi cần, ta chỉ việc đổi dấu tương ứng của $x_0$ và $y_0$.

Có thể cài đặt ý tưởng này như sau (lưu ý mã không xét trường hợp $a = b = 0$):

```{.cpp file=linear_diophantine_any}
int gcd(int a, int b, int& x, int& y) {
    if (b == 0) {
        x = 1;
        y = 0;
        return a;
    }
    int x1, y1;
    int d = gcd(b, a % b, x1, y1);
    x = y1;
    y = x1 - y1 * (a / b);
    return d;
}

bool find_any_solution(int a, int b, int c, int &x0, int &y0, int &g) {
    g = gcd(abs(a), abs(b), x0, y0);
    if (c % g) {
        return false;
    }

    x0 *= c / g;
    y0 *= c / g;
    if (a < 0) x0 = -x0;
    if (b < 0) y0 = -y0;
    return true;
}
```

## Tìm tất cả nghiệm

Từ một nghiệm $(x_0, y_0)$, ta có thể suy ra mọi nghiệm của phương trình đã cho.

Đặt $g = \gcd(a, b)$ và gọi $x_0, y_0$ là các số nguyên thỏa mãn:

$$a \cdot x_0 + b \cdot y_0 = c$$

Ta có thể cộng $b / g$ vào $x_0$ đồng thời trừ $a / g$ khỏi $y_0$ mà vẫn giữ nguyên đẳng thức:

$$a \cdot \left(x_0 + \frac{b}{g}\right) + b \cdot \left(y_0 - \frac{a}{g}\right) = a \cdot x_0 + b \cdot y_0 + a \cdot \frac{b}{g} - b \cdot \frac{a}{g} = c$$

Hiển nhiên có thể lặp lại phép biến đổi này. Do đó, mọi cặp số có dạng:

$$x = x_0 + k \cdot \frac{b}{g}$$

$$y = y_0 - k \cdot \frac{a}{g}$$

đều là nghiệm của phương trình Diophantine đã cho.

Vì phương trình là tuyến tính nên mọi nghiệm nằm trên cùng một đường thẳng; theo định nghĩa của $g$, đây là tập hợp tất cả các nghiệm có thể có của phương trình.

## Đếm nghiệm và tìm nghiệm trong một khoảng cho trước

Như phần trước đã nêu, nếu không đặt giới hạn cho nghiệm thì có vô số nghiệm. Trong phần này, ta giới hạn khoảng giá trị của $x$ và $y$, rồi đếm và liệt kê các nghiệm nằm trong những khoảng đó.

Cho hai khoảng $[min_x; max_x]$ và $[min_y; max_y]$. Ta chỉ xét các nghiệm nằm trong cả hai khoảng tương ứng.

Lưu ý: nếu $a$ hoặc $b$ bằng $0$, bài viết cho biết bài toán chỉ có một nghiệm. Trường hợp này không được xét ở đây.

Trước tiên, ta có thể tìm một nghiệm có giá trị $x$ nhỏ nhất sao cho $x \ge min_x$. Để làm vậy, ta tìm một nghiệm bất kỳ của phương trình Diophantine rồi dịch nghiệm đó để có $x \ge min_x$, dựa trên mô tả tập nghiệm ở phần trước. Việc này có thể thực hiện trong $O(1)$. Gọi giá trị nhỏ nhất này của $x$ là $l_{x1}$.

Tương tự, ta tìm giá trị lớn nhất của $x$ thỏa mãn $x \le max_x$ và gọi là $r_{x1}$.

Ta cũng tìm giá trị nhỏ nhất của $y$ $(y \ge min_y)$ và giá trị lớn nhất của $y$ $(y \le max_y)$. Gọi các giá trị tương ứng của $x$ là $l_{x2}$ và $r_{x2}$.

Tập nghiệm cuối cùng gồm tất cả nghiệm có $x$ thuộc giao của hai khoảng $[l_{x1}, r_{x1}]$ và $[l_{x2}, r_{x2}]$. Gọi giao này là $[l_x, r_x]$.

Mã dưới đây cài đặt ý tưởng đó. Lưu ý rằng ngay từ đầu ta chia $a$ và $b$ cho $g$. Vì phương trình $a x + b y = c$ tương đương với phương trình $\frac{a}{g} x + \frac{b}{g} y = \frac{c}{g}$, ta có thể dùng phương trình sau và có $\gcd(\frac{a}{g}, \frac{b}{g}) = 1$, nhờ đó các công thức được đơn giản hóa.

```{.cpp file=linear_diophantine_all}
void shift_solution(int & x, int & y, int a, int b, int cnt) {
    x += cnt * b;
    y -= cnt * a;
}

int find_all_solutions(int a, int b, int c, int minx, int maxx, int miny, int maxy) {
    int x, y, g;
    if (!find_any_solution(a, b, c, x, y, g))
        return 0;
    a /= g;
    b /= g;

    int sign_a = a > 0 ? +1 : -1;
    int sign_b = b > 0 ? +1 : -1;

    shift_solution(x, y, a, b, (minx - x) / b);
    if (x < minx)
        shift_solution(x, y, a, b, sign_b);
    if (x > maxx)
        return 0;
    int lx1 = x;

    shift_solution(x, y, a, b, (maxx - x) / b);
    if (x > maxx)
        shift_solution(x, y, a, b, -sign_b);
    int rx1 = x;

    shift_solution(x, y, a, b, -(miny - y) / a);
    if (y < miny)
        shift_solution(x, y, a, b, -sign_a);
    if (y > maxy)
        return 0;
    int lx2 = x;

    shift_solution(x, y, a, b, -(maxy - y) / a);
    if (y > maxy)
        shift_solution(x, y, a, b, sign_a);
    int rx2 = x;

    if (lx2 > rx2)
        swap(lx2, rx2);
    int lx = max(lx1, lx2);
    int rx = min(rx1, rx2);

    if (lx > rx)
        return 0;
    return (rx - lx) / abs(b) + 1;
}
```

Khi đã có $l_x$ và $r_x$, việc liệt kê nghiệm cũng đơn giản: duyệt $x = l_x + k \cdot \frac{b}{g}$ với mọi $k \ge 0$ cho đến khi $x = r_x$, rồi tìm giá trị $y$ tương ứng từ phương trình $a x + b y = c$.

## Tìm nghiệm có tổng $x + y$ nhỏ nhất

Ở đây, $x$ và $y$ cũng cần có giới hạn; nếu không, đáp án có thể tiến đến âm vô cùng.

Ý tưởng tương tự phần trước: tìm một nghiệm bất kỳ của phương trình Diophantine, rồi dịch nghiệm để thỏa mãn một số điều kiện.

Cuối cùng, dùng mô tả tập nghiệm để tìm giá trị nhỏ nhất:

$$x' = x + k \cdot \frac{b}{g},$$

$$y' = y - k \cdot \frac{a}{g}.$$

Lưu ý rằng tổng $x + y$ thay đổi như sau:

$$x' + y' = x + y + k \cdot \left(\frac{b}{g} - \frac{a}{g}\right) = x + y + k \cdot \frac{b-a}{g}$$

Nếu $a < b$, ta cần chọn giá trị nhỏ nhất có thể của $k$. Nếu $a > b$, ta cần chọn giá trị lớn nhất có thể của $k$. Nếu $a = b$, mọi nghiệm đều có cùng tổng $x + y$.

## Bài tập thực hành

* [Spoj - Crucial Equation](http://www.spoj.com/problems/CEQU/)
* [SGU 106](http://codeforces.com/problemsets/acmsguru/problem/99999/106)
* [Codeforces - Ebony and Ivory](http://codeforces.com/contest/633/problem/A)
* [Codechef - Get AC in one go](https://www.codechef.com/problems/COPR16G)
* [LightOj - Solutions to an equation](http://www.lightoj.com/volume_showproblem.php?problem=1306)
* [Atcoder - F - S = 1](https://atcoder.jp/contests/abc340/tasks/abc340_f)
