---
tags:
  - Translated
e_maxx_link: circles_intersection
---

# Giao điểm của hai đường tròn { #circle-circle-intersection }

Cho hai đường tròn trên mặt phẳng 2D, mỗi đường tròn được mô tả bởi tọa độ tâm và bán kính. Hãy tìm các điểm giao của chúng (các trường hợp có thể: một hoặc hai điểm, không giao nhau hoặc hai đường tròn trùng nhau).

## Lời giải { #solution }

Ta sẽ quy bài toán này về [bài toán giao điểm đường tròn - đường thẳng](circle-line-intersection.md).

Không mất tính tổng quát, giả sử đường tròn thứ nhất có tâm tại gốc tọa độ (nếu không đúng, ta có thể dời gốc tọa độ về tâm đường tròn thứ nhất và điều chỉnh tọa độ các điểm giao tương ứng khi xuất kết quả). Ta có hệ hai phương trình:

$$x^2+y^2=r_1^2$$

$$(x - x_2)^2 + (y - y_2)^2 = r_2^2$$

Trừ phương trình thứ nhất khỏi phương trình thứ hai để khử các bình phương của biến:

$$x^2+y^2=r_1^2$$

$$x \cdot (-2x_2) + y \cdot (-2y_2) + (x_2^2+y_2^2+r_1^2-r_2^2) = 0$$

Như vậy, ta đã quy bài toán ban đầu về bài toán tìm giao điểm của đường tròn thứ nhất và một đường thẳng:

$$Ax + By + C = 0$$

$$\begin{align}
A &= -2x_2 \\
B &= -2y_2 \\
C &= x_2^2+y_2^2+r_1^2-r_2^2
\end{align}$$

Và bài toán này có thể giải như mô tả trong [bài viết tương ứng](circle-line-intersection.md).

Trường hợp suy biến duy nhất cần xét riêng là khi tâm hai đường tròn trùng nhau. Khi đó $x_2=y_2=0$, nên $A=B=0$ và phương trình còn lại là $C=r_1^2-r_2^2=0$. Phương trình này được thỏa mãn đúng khi hai bán kính bằng nhau. Nếu bằng nhau, hai đường tròn trùng nhau và có vô số điểm giao; ngược lại, không có điểm giao nào.

## Bài tập luyện tập { #practice-problems }

- [RadarFinder](https://community.topcoder.com/stat?c=problem_statement&pm=7766)
- [Runaway to a shadow - Codeforces Round #357](http://codeforces.com/problemset/problem/681/E)
- [ASC 1 Problem F "Get out!"](http://codeforces.com/gym/100199/problem/F)
- [SPOJ: CIRCINT](http://www.spoj.com/problems/CIRCINT/)
- [UVA - 10301 - Rings and Glue](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=1242)
- [Codeforces 933C A Colorful Prospect](https://codeforces.com/problemset/problem/933/C)
- [TIMUS 1429 Biscuits](https://acm.timus.ru/problem.aspx?space=1&num=1429)
