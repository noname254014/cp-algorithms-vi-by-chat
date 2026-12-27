---
tags:
  - Original
---

# Sao và vạch { #stars-and-bars }

Sao và vạch là một kỹ thuật toán học để giải một số bài toán tổ hợp nhất định.
Nó xuất hiện mỗi khi bạn muốn đếm số cách nhóm các vật giống nhau.

## Định lý { #theorem }

Số cách đặt $n$ vật giống nhau vào $k$ hộp có nhãn là

$$\binom{n + k - 1}{n}.$$

Chứng minh bao gồm việc biến các vật thành các ngôi sao và phân tách các hộp bằng các vạch (do đó có tên gọi).
Ví dụ ta có thể biểu diễn bằng $\bigstar | \bigstar \bigstar |~| \bigstar \bigstar$ tình huống sau:
trong hộp thứ nhất có một vật, trong hộp thứ hai có hai vật, hộp thứ ba rỗng và trong hộp cuối có hai vật.
Đây là một cách chia 5 vật vào 4 hộp.

Khá rõ ràng rằng mỗi cách chia đều có thể biểu diễn bằng $n$ ngôi sao và $k - 1$ vạch, và mỗi hoán vị sao-vạch dùng $n$ ngôi sao và $k - 1$ vạch đều biểu diễn một cách chia.
Do đó số cách chia $n$ vật giống nhau vào $k$ hộp có nhãn bằng đúng số hoán vị của $n$ ngôi sao và $k - 1$ vạch.
[Hệ số nhị thức](binomial-coefficients.md) cho ta công thức mong muốn.

## Số tổng các số nguyên không âm { #number-of-non-negative-integer-sums }

Bài toán này là ứng dụng trực tiếp của định lý.

Bạn muốn đếm số nghiệm của phương trình

$$x_1 + x_2 + \dots + x_k = n$$

với $x_i \ge 0$.

Một lần nữa, ta có thể biểu diễn một nghiệm bằng sao và vạch.
Ví dụ nghiệm $1 + 3 + 0 = 4$ cho $n = 4$, $k = 3$ có thể biểu diễn bằng $\bigstar | \bigstar \bigstar \bigstar |$.

Dễ thấy rằng đây chính xác là định lý sao và vạch.
Do đó nghiệm là $\binom{n + k - 1}{n}$.

## Số tổng các số nguyên dương { #number-of-positive-integer-sums }

Định lý thứ hai cung cấp một cách diễn giải hay cho số nguyên dương. Xét các nghiệm của

$$x_1 + x_2 + \dots + x_k = n$$

với $x_i \ge 1$.

Ta có thể xét $n$ ngôi sao, nhưng lần này ta chỉ đặt _tối đa một vạch_ giữa các ngôi sao, vì hai vạch giữa các ngôi sao sẽ biểu diễn $x_i=0$, tức một hộp rỗng.
Có $n-1$ khoảng trống giữa các ngôi sao để đặt $k-1$ vạch, nên nghiệm là $\binom{n-1}{k-1}$.

## Số tổng các số nguyên có cận dưới { #number-of-lower-bound-integer-sums }

Điều này có thể dễ dàng mở rộng cho tổng số nguyên với các cận dưới khác nhau.
Tức ta muốn đếm số nghiệm của phương trình

$$x_1 + x_2 + \dots + x_k = n$$

với $x_i \ge a_i$.

Sau khi thay $x_i' := x_i - a_i$, ta nhận được phương trình biến đổi

$$(x_1' + a_i) + (x_2' + a_i) + \dots + (x_k' + a_k) = n$$

$$\Leftrightarrow ~ ~ x_1' + x_2' + \dots + x_k' = n - a_1 - a_2 - \dots - a_k$$

với $x_i' \ge 0$.
Vậy ta đã quy bài toán về trường hợp đơn giản hơn với $x_i' \ge 0$ và lại có thể áp dụng định lý sao và vạch.

## Số tổng các số nguyên có cận trên { #number-of-upper-bound-integer-sums }

Với sự trợ giúp của [nguyên lý bù trừ](./inclusion-exclusion.md), bạn cũng có thể đặt giới hạn cận trên cho các số nguyên.
Xem mục [Số tổng các số nguyên có cận trên](./inclusion-exclusion.md#number-of-upper-bound-integer-sums) trong bài viết tương ứng.

## Bài tập { #practice-problems }

* [Codeforces - Array](https://codeforces.com/contest/57/problem/C)
* [Codeforces - Kyoya and Coloured Balls](https://codeforces.com/problemset/problem/553/A)
* [Codeforces - Colorful Bricks](https://codeforces.com/contest/1081/problem/C)
* [Codeforces - Two Arrays](https://codeforces.com/problemset/problem/1288/C)
* [Codeforces - One-Dimensional Puzzle](https://codeforces.com/contest/1931/problem/G)
