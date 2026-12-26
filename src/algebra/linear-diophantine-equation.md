---
tags:
  - Translated
e_maxx_link: diofant_2_equation
---

# Phương trình Diophantine tuyến tính (Linear Diophantine Equation) {: #linear-diophantine-equation}

Phương trình Diophantine tuyến tính hai ẩn có dạng:

$$ax+by=c,$$

trong đó $a,b,c$ là các số nguyên đã biết và $x,y$ là các số nguyên cần tìm. Các bài toán thường gặp gồm: tìm một nghiệm, tìm mọi nghiệm, đếm/liệt kê nghiệm trong một khoảng và tìm nghiệm tối ưu theo một tiêu chí cho trước.

## Trường hợp suy biến (Degenerate case) {: #the-degenerate-case}

Nếu $a=b=0$, phương trình trở thành $0=c$. Khi $c=0$, mọi cặp số nguyên $(x,y)$ đều là nghiệm; khi $c\ne0$, phương trình vô nghiệm. Trong phần còn lại, ta giả sử $a,b$ không đồng thời bằng 0.

## Lời giải giải tích (Analytic solution) {: #analytic-solution}

Với $a\ne0$ và $b\ne0$, phương trình có thể được xét dưới dạng đồng dư:

$$ax\equiv c\pmod b,\qquad by\equiv c\pmod a.$$

Giả sử xét phương trình đầu. Nếu $a$ và $b$ nguyên tố cùng nhau, ta có:

$$x\equiv ca^{-1}\pmod b,$$

trong đó $a^{-1}$ là [nghịch đảo modulo](module-inverse.md) của $a$ theo modulo $b$.

Nếu $a,b$ không nguyên tố cùng nhau, đặt $g=\gcd(a,b)$. Mọi giá trị $ax\bmod b$ đều chia hết cho $g$, nên nghiệm chỉ tồn tại khi $g\mid c$. Khi điều kiện này được thỏa mãn, chia phương trình cho $g$:

$$(a/g)x\equiv(c/g)\pmod{b/g}.$$

Hai số $a/g$ và $b/g$ nguyên tố cùng nhau, vì thế có thể tìm $x$ bằng nghịch đảo modulo. Sau đó tính:

$$y=\frac{c-ax}{b}.$$

## Lời giải bằng thuật toán (Algorithmic solution) {: #algorithmic-solution}

**Đẳng thức Bézout** khẳng định rằng, với $g=\gcd(a,b)$, tồn tại các số nguyên $x_g,y_g$ sao cho:

$$ax_g+by_g=g.$$

Hơn nữa, $g$ là số nguyên dương nhỏ nhất có thể biểu diễn dưới dạng $ax+by$; mọi tổ hợp tuyến tính nguyên của $a,b$ đều là bội của $g$.

Vì vậy, phương trình $ax+by=c$ có nghiệm nguyên khi và chỉ khi $g\mid c$. Ta dùng [thuật toán Euclid mở rộng](extended-euclid-algorithm.md) để tìm $g,x_g,y_g$. Nếu $c$ chia hết cho $g$, nhân hai hệ số với $c/g$ sẽ thu được một nghiệm:

$$x_0=x_g\cdot\frac cg,\qquad y_0=y_g\cdot\frac cg.$$

Cách làm vẫn đúng khi $a$ hoặc $b$ âm; cần điều chỉnh dấu của các hệ số tương ứng.

```cpp title="linear_diophantine_any"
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

Đoạn mã giả định không rơi vào trường hợp suy biến $a=b=0$.

## Tìm tất cả nghiệm (Getting all solutions) {: #getting-all-solutions}

Giả sử $(x_0,y_0)$ là một nghiệm và $g=\gcd(a,b)$. Nếu tăng $x_0$ thêm $b/g$ đồng thời giảm $y_0$ đi $a/g$, vế trái không đổi:

$$a\left(x_0+\frac bg\right)+b\left(y_0-\frac ag\right)=ax_0+by_0=c.$$

Do đó, mọi nghiệm có dạng:

$$x=x_0+k\cdot\frac bg,\qquad y=y_0-k\cdot\frac ag,$$

với $k\in\mathbb Z$. Đây là toàn bộ nghiệm nguyên của phương trình; các nghiệm nằm trên cùng một đường thẳng trong mặt phẳng tọa độ.

## Đếm nghiệm trong các khoảng (Solutions in a given interval) {: #finding-the-number-of-solutions-and-the-solutions-in-a-given-interval}

Giả sử cần tìm các nghiệm thỏa mãn:

$$min_x\le x\le max_x,\qquad min_y\le y\le max_y.$$

Từ công thức nghiệm tổng quát, cả $x$ và $y$ đều là hàm tuyến tính theo tham số nguyên $k$. Vì thế, mỗi điều kiện giới hạn tạo ra một khoảng giá trị hợp lệ cho $k$. Giao của các khoảng này cho biết có bao nhiêu nghiệm; nếu giao rỗng thì không có nghiệm phù hợp.

Có thể thực hiện bằng cách dịch chuyển một nghiệm bất kỳ theo bước $b/g$ và $-a/g$ để đưa tọa độ vào các giới hạn, sau đó tính giao các khoảng. Cần xử lý riêng trường hợp $a=0$ hoặc $b=0$ và chú ý phép chia nguyên âm theo quy ước của C++.

```cpp title="linear_diophantine_all"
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

Khi đã tìm được khoảng $[l_x,r_x]$, có thể liệt kê tất cả nghiệm bằng cách tăng $x$ theo bước $|b|/g$ và tính $y$ từ phương trình ban đầu. Cài đặt trên cần các điều kiện đầu vào phù hợp để tránh chia cho 0.

## Nghiệm có tổng $x+y$ nhỏ nhất (Minimum value of x + y) {: #find-the-solution-with-minimum-value-of-x-y}

Bài toán tối ưu cần có thêm giới hạn cho $x,y$; nếu không, tổng có thể không bị chặn dưới. Với nghiệm tổng quát:

$$x'=x+k\cdot\frac bg,\qquad y'=y-k\cdot\frac ag,$$

ta có:

$$x'+y'=x+y+k\cdot\frac{b-a}{g}.$$

Do đó, dấu của $b-a$ quyết định hướng cần dịch chuyển tham số $k$: nếu $a<b$, chọn $k$ nhỏ nhất có thể; nếu $a>b$, chọn $k$ lớn nhất có thể. Nếu $a=b$, mọi nghiệm có cùng tổng $x+y$.

## Bài tập luyện tập (Practice problems) {: #practice-problems}

- [SPOJ - Crucial Equation](https://www.spoj.com/problems/CEQU/)
- [Codeforces - Ebony and Ivory](https://codeforces.com/contest/633/problem/A)
- [CodeChef - Get AC in one go](https://www.codechef.com/problems/COPR16G)
- [AtCoder - F - S = 1](https://atcoder.jp/contests/abc340/tasks/abc340_f)
