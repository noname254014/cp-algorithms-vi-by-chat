---
tags:
  - Translated
e_maxx_link: circles_intersection
---

> **B?n d?ch:** [B?i g?c](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/geometry/circle-circle-intersection.md); gi?y ph?p [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Giao điểm vòng tròn

Bạn có hai đường tròn trên mặt phẳng 2D, mỗi đường tròn được mô tả là tọa độ tâm và bán kính của nó. Tìm giao điểm của chúng (các trường hợp có thể xảy ra: một hoặc hai điểm, không có giao điểm hoặc đường tròn nào trùng nhau).

## Giải pháp

Hãy giảm vấn đề này xuống [circle-line intersection problem](circle-line-intersection.md).

Giả sử không mất tính tổng quát rằng đường tròn thứ nhất có tâm tại gốc tọa độ (nếu điều này không đúng, chúng ta có thể di chuyển gốc tọa độ về tâm của đường tròn thứ nhất và điều chỉnh tọa độ các điểm giao nhau cho phù hợp tại thời điểm xuất ra). Ta có hệ hai phương trình:

$$x^2+y^2=r_1^2$$

$$(x - x_2)^2 + (y - y_2)^2 = r_2^2$$

Trừ phương trình thứ nhất khỏi phương trình thứ hai để loại bỏ lũy thừa thứ hai của biến:

$$x^2+y^2=r_1^2$$

$$x \cdot (-2x_2) + y \cdot (-2y_2) + (x_2^2+y_2^2+r_1^2-r_2^2) = 0$$

Vì vậy, chúng ta đã rút gọn bài toán ban đầu thành bài toán tìm giao điểm của đường tròn đầu tiên và một đường thẳng:

$$Ax + By + C = 0$$

$$\begin{align}
A &= -2x_2 \\
B &= -2y_2 \\
C &= x_2^2+y_2^2+r_1^2-r_2^2
\end{align}$$

Và vấn đề này có thể được giải quyết như được mô tả trong [corresponding article](circle-line-intersection.md).

Trường hợp suy biến duy nhất chúng ta cần xét riêng là khi tâm của các đường tròn trùng nhau. Trong trường hợp này là $x_2=y_2=0$, nên $A=B=0$ và phương trình còn lại là $C=r_1^2-r_2^2=0$. Phương trình này được thỏa mãn chính xác khi bán kính bằng nhau. Nếu chúng bằng nhau thì các đường tròn trùng nhau và có vô số giao điểm; nếu không thì không có giao lộ.

## Vấn đề thực hành

- [RadarFinder](https://community.topcoder.com/stat?c=problem_statement&pm=7766)
- [Runaway to a shadow - Codeforces Round #357](http://codeforces.com/problemset/problem/681/E)
- [ASC 1 Problem F "Get out!"](http://codeforces.com/gym/100199/problem/F)
- [SPOJ: CIRCINT](http://www.spoj.com/problems/CIRCINT/)
- [UVA - 10301 - Rings and Glue](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=1242)
- [Codeforces 933C A Colorful Prospect](https://codeforces.com/problemset/problem/933/C)
- [TIMUS 1429 Biscuits](https://acm.timus.ru/problem.aspx?space=1&num=1429)
