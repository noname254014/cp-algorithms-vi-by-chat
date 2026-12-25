---
tags:
  - Translated
e_maxx_link: diofant_2_equation
---

# Phương trình Diophantine tuyến tính { #linear-diophantine-equation }

Phương trình Diophantine tuyến tính (hai ẩn) là phương trình có dạng tổng quát:

$$ax + by = c$$

trong đó $a$, $b$, $c$ là các số nguyên cho trước, còn $x$, $y$ là các số nguyên cần tìm.

Trong bài này, ta xét một số bài toán cổ điển về loại phương trình này:

* tìm một nghiệm
* tìm tất cả các nghiệm
* tìm số nghiệm và liệt kê các nghiệm trong một khoảng cho trước
* tìm nghiệm có giá trị $x + y$ nhỏ nhất

## Trường hợp suy biến { #the-degenerate-case }

Một trường hợp suy biến cần lưu ý là khi $a = b = 0$. Dễ thấy rằng khi đó phương trình hoặc vô nghiệm, hoặc có vô số nghiệm, tùy vào việc $c = 0$ hay không. Trong phần còn lại của bài, ta bỏ qua trường hợp này.

## Nghiệm giải tích { #analytic-solution }

Khi $a \neq 0$ và $b \neq 0$, phương trình $ax+by=c$ có thể được xét một cách tương đương dưới một trong hai dạng sau:

\begin{align}
ax &\equiv c \pmod b \\
by &\equiv c \pmod a
\end{align}

Không mất tính tổng quát, giả sử $b \neq 0$ và xét phương trình thứ nhất. Khi $a$ và $b$ nguyên tố cùng nhau, nghiệm của nó là

$$x \equiv ca^{-1} \pmod b,$$

trong đó $a^{-1}$ là [nghịch đảo modulo](module-inverse.md) của $a$ theo modulo $b$.

Khi $a$ và $b$ không nguyên tố cùng nhau, giá trị của $ax$ modulo $b$ với mọi số nguyên $x$ đều chia hết cho $g=\gcd(a, b)$, nên nghiệm chỉ tồn tại khi $c$ chia hết cho $g$. Trong trường hợp này, có thể tìm một nghiệm bằng cách rút gọn phương trình cho $g$:

$$(a/g) x \equiv (c/g) \pmod{b/g}.$$

Theo định nghĩa của $g$, hai số $a/g$ và $b/g$ nguyên tố cùng nhau, nên nghiệm được cho tường minh bởi

$$\begin{cases}
x \equiv (c/g)(a/g)^{-1}\pmod{b/g},\\
y = \frac{c-ax}{b}.
\end{cases}$$

## Giải bằng thuật toán { #algorithmic-solution }

**Bổ đề Bézout** (còn gọi là đẳng thức Bézout) là một kết quả hữu ích giúp ta hiểu lời giải sau đây. 

> Đặt $g = \gcd(a,b)$. Khi đó tồn tại các số nguyên $x,y$ sao cho $ax + by = g$.
> 
> Hơn nữa, $g$ là số nguyên dương nhỏ nhất có thể viết được dưới dạng $ax + by$; mọi số nguyên có dạng $ax + by$ đều là bội của $g$. 

Để tìm một nghiệm của phương trình Diophantine 2 ẩn, bạn có thể dùng [thuật toán Euclid mở rộng](extended-euclid-algorithm.md). Trước hết, giả sử $a$ và $b$ không âm. Khi áp dụng thuật toán Euclid mở rộng cho $a$ và $b$, ta tìm được ước chung lớn nhất $g$ của chúng cùng 2 số $x_g$ và $y_g$ sao cho:

$$a x_g + b y_g = g$$

Nếu $c$ chia hết cho $g = \gcd(a, b)$ thì phương trình Diophantine đã cho có nghiệm, ngược lại nó vô nghiệm. Chứng minh rất đơn giản: tổ hợp tuyến tính của hai số luôn chia hết cho ước chung của chúng.

Bây giờ giả sử $c$ chia hết cho $g$, khi đó ta có:

$$a \cdot x_g \cdot \frac{c}{g} + b \cdot y_g \cdot \frac{c}{g} = c$$

Do đó một trong các nghiệm của phương trình Diophantine là:

$$x_0 = x_g \cdot \frac{c}{g},$$

$$y_0 = y_g \cdot \frac{c}{g}.$$

Ý tưởng trên vẫn đúng khi $a$ hoặc $b$ hoặc cả hai đều âm. Ta chỉ cần đổi dấu $x_0$ và $y_0$ khi cần.

Cuối cùng, ta có thể cài đặt ý tưởng này như sau (lưu ý rằng mã này không xét trường hợp $a = b = 0$):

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

## Tìm tất cả các nghiệm { #getting-all-solutions }

Từ một nghiệm $(x_0, y_0)$, ta có thể suy ra tất cả các nghiệm của phương trình đã cho.

Đặt $g = \gcd(a, b)$ và gọi $x_0, y_0$ là các số nguyên thỏa mãn:

$$a \cdot x_0 + b \cdot y_0 = c$$

Ta thấy rằng nếu cộng thêm $b / g$ vào $x_0$, đồng thời trừ $a / g$ khỏi $y_0$, thì đẳng thức vẫn đúng:

$$a \cdot \left(x_0 + \frac{b}{g}\right) + b \cdot \left(y_0 - \frac{a}{g}\right) = a \cdot x_0 + b \cdot y_0 + a \cdot \frac{b}{g} - b \cdot \frac{a}{g} = c$$

Hiển nhiên quá trình này có thể được lặp lại, nên tất cả các số có dạng:

$$x = x_0 + k \cdot \frac{b}{g}$$

$$y = y_0 - k \cdot \frac{a}{g}$$

đều là nghiệm của phương trình Diophantine đã cho.

Vì phương trình là tuyến tính nên mọi nghiệm đều nằm trên cùng một đường thẳng, và theo định nghĩa của $g$, đây chính là tập tất cả các nghiệm của phương trình Diophantine đã cho.

## Tìm số nghiệm và các nghiệm trong một khoảng cho trước { #finding-the-number-of-solutions-and-the-solutions-in-a-given-interval }

Từ phần trước có thể thấy rõ rằng nếu không đặt ra ràng buộc nào cho nghiệm thì sẽ có vô số nghiệm. Vì vậy trong phần này, ta thêm ràng buộc về khoảng giá trị của $x$ và $y$, rồi tìm cách đếm và liệt kê tất cả các nghiệm.

Cho hai khoảng $[min_x; max_x]$ và $[min_y; max_y]$, và giả sử ta chỉ muốn tìm các nghiệm nằm trong hai khoảng này.

Lưu ý rằng nếu $a$ hoặc $b$ bằng $0$ thì bài toán chỉ có một nghiệm. Ta không xét trường hợp này ở đây.

<!-- vi:them -->
> **Ghi chú của người dịch:** khẳng định "chỉ có một nghiệm" ở trên không đúng. Chẳng hạn khi $a = 0$, $b \neq 0$ và $c$ chia hết cho $b$ thì $y = \frac{c}{b}$ được xác định duy nhất, còn $x$ nhận giá trị nguyên bất kỳ. Vì vậy, nếu $y$ nằm trong $[min_y; max_y]$ thì có $max_x - min_x + 1$ nghiệm. Trường hợp $b = 0$ tương tự.
<!-- /vi:them -->

Trước hết, ta có thể tìm nghiệm có $x$ nhỏ nhất thỏa mãn $x \ge min_x$. Để làm vậy, đầu tiên ta tìm một nghiệm bất kỳ của phương trình Diophantine. Sau đó, ta tịnh tiến nghiệm này để được $x \ge min_x$ (dựa trên những gì đã biết về tập tất cả các nghiệm ở phần trước). Việc này làm được trong $O(1)$.
Ký hiệu giá trị $x$ nhỏ nhất này là $l_{x1}$.

Tương tự, ta có thể tìm giá trị $x$ lớn nhất thỏa mãn $x \le max_x$. Ký hiệu giá trị $x$ lớn nhất này là $r_{x1}$.

Tương tự, ta có thể tìm giá trị nhỏ nhất của $y$ $(y \ge min_y)$ và giá trị lớn nhất của $y$ $(y \le max_y)$. Ký hiệu các giá trị $x$ tương ứng là $l_{x2}$ và $r_{x2}$.

Kết quả cuối cùng là tất cả các nghiệm có x thuộc giao của $[l_{x1}, r_{x1}]$ và $[l_{x2}, r_{x2}]$. Ký hiệu giao này là $[l_x, r_x]$.

Dưới đây là mã cài đặt ý tưởng này.
Chú ý rằng ngay từ đầu ta chia $a$ và $b$ cho $g$.
Vì phương trình $a x + b y = c$ tương đương với phương trình $\frac{a}{g} x + \frac{b}{g} y = \frac{c}{g}$, ta có thể dùng phương trình sau để thay thế, khi đó có $\gcd(\frac{a}{g}, \frac{b}{g}) = 1$, giúp các công thức đơn giản hơn.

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

Khi đã có $l_x$ và $r_x$, việc liệt kê tất cả các nghiệm cũng rất đơn giản. Chỉ cần duyệt qua $x = l_x + k \cdot \frac{b}{g}$ với mọi $k \ge 0$ cho đến khi $x = r_x$, rồi tìm giá trị $y$ tương ứng bằng phương trình $a x + b y = c$.

## Tìm nghiệm có giá trị $x + y$ nhỏ nhất { #find-the-solution-with-minimum-value-of-x-y }

Ở đây, $x$ và $y$ cũng cần có ràng buộc nào đó, nếu không đáp án có thể là âm vô cùng.

Ý tưởng tương tự phần trước: ta tìm một nghiệm bất kỳ của phương trình Diophantine, rồi tịnh tiến nghiệm đó để thỏa mãn một số điều kiện.

Cuối cùng, dùng hiểu biết về tập tất cả các nghiệm để tìm giá trị nhỏ nhất:

$$x' = x + k \cdot \frac{b}{g},$$

$$y' = y - k \cdot \frac{a}{g}.$$

Chú ý rằng $x + y$ thay đổi như sau:

$$x' + y' = x + y + k \cdot \left(\frac{b}{g} - \frac{a}{g}\right) = x + y + k \cdot \frac{b-a}{g}$$

Nếu $a < b$, ta cần chọn giá trị $k$ nhỏ nhất có thể. Nếu $a > b$, ta cần chọn giá trị $k$ lớn nhất có thể. Nếu $a = b$, mọi nghiệm đều có cùng tổng $x + y$.

## Bài tập luyện tập { #practice-problems }

* [Spoj - Crucial Equation](http://www.spoj.com/problems/CEQU/)
* [SGU 106](http://codeforces.com/problemsets/acmsguru/problem/99999/106)
* [Codeforces - Ebony and Ivory](http://codeforces.com/contest/633/problem/A)
* [Codechef - Get AC in one go](https://www.codechef.com/problems/COPR16G)
* [LightOj - Solutions to an equation](http://www.lightoj.com/volume_showproblem.php?problem=1306)
* [Atcoder - F - S = 1](https://atcoder.jp/contests/abc340/tasks/abc340_f)
