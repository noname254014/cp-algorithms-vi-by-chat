---
tags:
  - Translated
e_maxx_link: diofant_1_equation
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/linear_congruence_equation.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Phương trình đồng dư tuyến tính

Phương trình có dạng:

$$a \cdot x \equiv b \pmod n,$$

trong đó $a$, $b$ và $n$ là các số nguyên đã cho, còn $x$ là số nguyên cần tìm.

Ta cần tìm giá trị $x$ trong đoạn $[0, n-1]$. (Trên toàn bộ trục số có thể có vô hạn nghiệm, cách nhau một lượng $n \cdot k$, với $k$ là số nguyên bất kỳ.) Nếu nghiệm không duy nhất, ta sẽ xét cách tìm tất cả nghiệm.

## Giải bằng cách tìm phần tử nghịch đảo

Trước hết, xét trường hợp đơn giản hơn khi $a$ và $n$ **nguyên tố cùng nhau** ($\gcd(a, n) = 1$). Khi đó, ta có thể tìm [nghịch đảo](module-inverse.md) của $a$, nhân hai vế phương trình với phần tử nghịch đảo này để thu được nghiệm **duy nhất**:

$$x \equiv b \cdot a ^ {- 1} \pmod n$$

Bây giờ xét trường hợp $a$ và $n$ **không nguyên tố cùng nhau** ($\gcd(a, n) \ne 1$). Khi đó, phương trình không phải lúc nào cũng có nghiệm (chẳng hạn, $2 \cdot x \equiv 1 \pmod 4$ vô nghiệm).

Đặt $g = \gcd(a, n)$, tức là [ước chung lớn nhất](euclid-algorithm.md) của $a$ và $n$; trong trường hợp này, $g$ lớn hơn 1.

Nếu $b$ không chia hết cho $g$, phương trình vô nghiệm. Thật vậy, với mọi $x$, vế trái của phương trình $a \cdot x \pmod n$ luôn chia hết cho $g$, còn vế phải thì không chia hết cho $g$; do đó phương trình không thể có nghiệm.

Nếu $b$ chia hết cho $g$, chia cả hai vế của phương trình cho $g$ (tức chia $a$, $b$ và $n$ cho $g$), ta được phương trình mới:

$$a^\prime \cdot x \equiv b^\prime \pmod{n^\prime}$$

Trong phương trình này, $a^\prime$ và $n^\prime$ nguyên tố cùng nhau, nên ta đã biết cách giải. Gọi $x^\prime$ là nghiệm tìm được cho $x$.

Hiển nhiên, $x^\prime$ cũng là nghiệm của phương trình ban đầu, nhưng **không phải nghiệm duy nhất**. Có thể chứng minh phương trình ban đầu có đúng $g$ nghiệm, với dạng:

$$x_i \equiv (x^\prime + i\cdot n^\prime) \pmod n \quad \text{for } i = 0 \ldots g-1$$

Tóm lại, số nghiệm của phương trình đồng dư tuyến tính bằng $g = \gcd(a, n)$ hoặc bằng 0.

## Giải bằng thuật toán Euclid mở rộng

Ta có thể viết lại phương trình đồng dư dưới dạng phương trình Diophantine:

$$a \cdot x + n \cdot k = b,$$

trong đó $x$ và $k$ là các số nguyên cần tìm.

Phương pháp giải phương trình này được trình bày trong bài [Phương trình Diophantine tuyến tính](linear-diophantine-equation.md) và sử dụng [thuật toán Euclid mở rộng](extended-euclid-algorithm.md).

Bài viết đó cũng mô tả cách tìm mọi nghiệm của phương trình từ một nghiệm đã biết; nếu xem xét kỹ, phương pháp này hoàn toàn tương đương với cách trình bày ở phần trước.
