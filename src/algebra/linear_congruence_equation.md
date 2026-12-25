---
tags:
  - Translated
e_maxx_link: diofant_1_equation
---

# Phương trình đồng dư tuyến tính { #linear-congruence-equation }

Phương trình này có dạng:

$$a \cdot x \equiv b \pmod n,$$

trong đó $a$, $b$ và $n$ là các số nguyên cho trước, còn $x$ là ẩn số nguyên.

Yêu cầu tìm giá trị $x$ trong đoạn $[0, n-1]$ (rõ ràng trên toàn trục số có thể có vô số nghiệm khác nhau một lượng $n \cdot k$, với $k$ là số nguyên bất kỳ). Nếu nghiệm không duy nhất, ta cũng sẽ xét cách lấy tất cả các nghiệm.

## Lời giải bằng cách tìm phần tử nghịch đảo { #solution-by-finding-the-inverse-element }

Trước tiên hãy xét trường hợp đơn giản hơn khi $a$ và $n$ **nguyên tố cùng nhau** ($\gcd(a, n) = 1$).
Khi đó ta có thể tìm [nghịch đảo](module-inverse.md) của $a$, nhân cả hai vế của phương trình với nghịch đảo đó, và thu được nghiệm **duy nhất**.

$$x \equiv b \cdot a ^ {- 1} \pmod n$$

Bây giờ xét trường hợp khi $a$ và $n$ **không nguyên tố cùng nhau** ($\gcd(a, n) \ne 1$).
Khi đó nghiệm không phải lúc nào cũng tồn tại (ví dụ $2 \cdot x \equiv 1 \pmod 4$ vô nghiệm).

Đặt $g = \gcd(a, n)$, tức là [ước chung lớn nhất](euclid-algorithm.md) của $a$ và $n$ (trong trường hợp này lớn hơn một).

Khi đó nếu $b$ không chia hết cho $g$, phương trình vô nghiệm. Thật vậy, với mọi $x$, vế trái của phương trình $a \cdot x \pmod n$ luôn chia hết cho $g$, trong khi vế phải lại không chia hết cho $g$, do đó phương trình không có nghiệm.

Nếu $g$ là ước của $b$, thì bằng cách chia cả hai vế của phương trình cho $g$ (tức là chia $a$, $b$ và $n$ cho $g$), ta thu được phương trình mới:

$$a^\prime \cdot x \equiv b^\prime \pmod{n^\prime}$$

trong đó $a^\prime$ và $n^\prime$ đã nguyên tố cùng nhau, và ta đã biết cách giải phương trình dạng này.
Ta thu được $x^\prime$ là một nghiệm của $x$.

Rõ ràng $x^\prime$ cũng là một nghiệm của phương trình ban đầu.
Tuy nhiên nó sẽ **không phải là nghiệm duy nhất**.
Có thể chứng minh rằng phương trình ban đầu có đúng $g$ nghiệm, và chúng có dạng như sau:

$$x_i \equiv (x^\prime + i\cdot n^\prime) \pmod n \quad \text{với } i = 0 \ldots g-1$$

Tóm lại, ta có thể nói **số lượng nghiệm** của phương trình đồng dư tuyến tính bằng $g = \gcd(a, n)$ hoặc bằng không.

## Lời giải bằng thuật toán Euclid mở rộng { #solution-with-the-extended-euclidean-algorithm }

Ta có thể viết lại phương trình đồng dư tuyến tính thành phương trình Diophantine sau:

$$a \cdot x + n \cdot k = b,$$

trong đó $x$ và $k$ là các ẩn số nguyên.

Phương pháp giải phương trình này được mô tả trong bài viết tương ứng [Phương trình Diophantine tuyến tính](linear-diophantine-equation.md) và bao gồm việc áp dụng [thuật toán Euclid mở rộng](extended-euclid-algorithm.md).

Bài viết đó cũng mô tả cách tìm tất cả các nghiệm của phương trình từ một nghiệm đã tìm được, và khi xem xét kỹ thì phương pháp này hoàn toàn tương đương với phương pháp trình bày ở mục trước.
