---
tags:
  - Translated
e_maxx_link: segment_to_line
---

# Tìm phương trình đường thẳng đi qua một đoạn thẳng { #finding-the-equation-of-a-line-for-a-segment }

Bài toán là: cho tọa độ hai đầu mút của một đoạn thẳng, hãy dựng đường thẳng đi qua nó.

Ta giả sử đoạn thẳng không suy biến, tức là có độ dài lớn hơn không (nếu không, tất nhiên có vô số đường thẳng khác nhau đi qua nó).

### Trường hợp hai chiều { #two-dimensional-case }

Gọi đoạn thẳng đã cho là $PQ$, tức là ta biết tọa độ các đầu mút $P_x , P_y , Q_x , Q_y$ của nó.

Ta cần dựng **phương trình của đường thẳng trong mặt phẳng** đi qua đoạn thẳng này, tức là tìm các hệ số $A , B , C$ trong phương trình đường thẳng:

$$A x + B y + C = 0.$$

Lưu ý rằng với các bộ ba $(A, B, C)$ cần tìm có **vô số** nghiệm mô tả đoạn thẳng đã cho:
bạn có thể nhân cả ba hệ số với một số khác không bất kỳ và vẫn thu được cùng một đường thẳng.
Vì vậy, bài toán của ta là tìm một trong các bộ ba đó.

Dễ dàng kiểm tra (bằng cách thay các biểu thức này và tọa độ của các điểm $P$ và $Q$ vào phương trình đường thẳng) rằng bộ hệ số sau phù hợp:

$$\begin{align}
A &= P_y - Q_y, \\
B &= Q_x - P_x, \\
C &= - A P_x - B P_y.
\end{align}$$

### Trường hợp số nguyên { #integer-case }

Một ưu điểm quan trọng của phương pháp dựng đường thẳng này là nếu tọa độ các đầu mút là số nguyên, thì các hệ số thu được cũng sẽ là **số nguyên**. Trong một số trường hợp, điều này cho phép thực hiện các phép toán hình học mà không cần dùng đến số thực.

Tuy nhiên, có một nhược điểm nhỏ: với cùng một đường thẳng, các bộ ba hệ số khác nhau có thể thu được.
Để tránh điều này trong khi vẫn giữ hệ số nguyên, chuẩn hóa các hệ số như sau. Tìm [ước chung lớn nhất](../algebra/euclid-algorithm.md) của các số $| A | , | B | , | C |$, chia cả ba hệ số cho nó, rồi chuẩn hóa dấu: nếu $A <0$ hoặc $A = 0, B <0$ thì nhân cả ba hệ số với $-1$.
Kết quả là các đường thẳng giống nhau sẽ cho ra các bộ ba hệ số giống nhau, giúp việc kiểm tra hai đường thẳng có trùng nhau hay không trở nên dễ dàng.

### Trường hợp số thực { #real-case }

Khi làm việc với số thực, bạn nên luôn ý thức đến sai số.

Các hệ số $A$ và $B$ sẽ có độ lớn cùng cỡ với tọa độ ban đầu, còn hệ số $C$ có độ lớn cỡ bình phương của chúng. Đây có thể đã là các số khá lớn, và chẳng hạn khi ta [giao hai đường thẳng](lines-intersection.md), chúng sẽ trở nên lớn hơn nữa, có thể dẫn đến sai số làm tròn lớn ngay cả khi tọa độ các điểm đầu mút chỉ cỡ $10^3$.

Vì vậy, khi làm việc với số thực, nên thực hiện **chuẩn hóa**, điều này khá đơn giản: cụ thể là chọn các hệ số sao cho $A ^ 2 + B ^ 2 = 1$. Để làm điều đó, tính số $Z$:

$$Z = \sqrt{A ^ 2 + B ^ 2},$$

rồi chia cả ba hệ số $A , B , C$ cho nó.

Như vậy, độ lớn của các hệ số $A$ và $B$ sẽ không phụ thuộc vào độ lớn của tọa độ đầu vào, còn hệ số $C$ sẽ có độ lớn cùng cỡ với tọa độ đầu vào. Trong thực tế, điều này dẫn đến cải thiện đáng kể độ chính xác của tính toán.

Cuối cùng, ta đề cập đến **so sánh** các đường thẳng — thực ra, sau chuẩn hóa như vậy, với cùng một đường thẳng chỉ có thể thu được hai bộ ba hệ số: sai khác nhau ở phép nhân với $-1$.
Tương ứng, nếu ta chuẩn hóa thêm có xét dấu (nếu $A < -\varepsilon$ hoặc $| A | < \varepsilon$, $B <- \varepsilon$ thì nhân với $-1$), các hệ số thu được sẽ là duy nhất.

### Trường hợp ba chiều và đa chiều { #three-dimensional-and-multidimensional-case }

Ngay cả trong trường hợp ba chiều cũng **không có phương trình đơn giản** nào mô tả một đường thẳng (nó có thể được định nghĩa là giao của hai mặt phẳng, tức là một hệ hai phương trình, nhưng đây là phương pháp bất tiện).

Do đó, trong trường hợp ba chiều và đa chiều ta phải dùng **phương pháp tham số hóa đường thẳng**, tức là biểu diễn đường thẳng bằng một điểm $p$ và một vectơ $v$:

$$p + v t, ~~~ t \in \mathbb{R}.$$

Tức là, đường thẳng là tập hợp tất cả các điểm có thể thu được từ một điểm $p$ bằng cách cộng vectơ $v$ nhân với một hệ số bất kỳ.

**Dựng** đường thẳng theo dạng tham số từ tọa độ các đầu mút của đoạn thẳng rất đơn giản, ta chỉ cần lấy một đầu mút của đoạn làm điểm $p$, và vectơ từ đầu mút thứ nhất đến đầu mút thứ hai làm vectơ $v$.
