---
tags:
  - Original
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/polynomial.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Phép toán trên đa thức và chuỗi

Trong lập trình thi đấu, đặc biệt là các bài toán liên quan đến đếm, ta thường quy bài toán về việc tính toán trên đa thức và chuỗi lũy thừa hình thức.

Các phép toán này gồm nhân đa thức, nội suy và những phép toán phức tạp hơn như logarit, hàm mũ của đa thức. Bài viết này giới thiệu khái quát các phép toán đó và những cách tiếp cận phổ biến.

## Khái niệm và tính chất cơ bản

Trong phần này, ta tập trung vào định nghĩa và các tính chất “trực giác” của những phép toán trên đa thức. Chi tiết kỹ thuật về cách cài đặt và độ phức tạp sẽ được trình bày ở các phần sau.

### Nhân đa thức

!!! info "Định nghĩa"
	**Đa thức một biến** là biểu thức có dạng $A(x) = a_0 + a_1 x + \dots + a_n x^n$.

Các giá trị $a_0, \dots, a_n$ là hệ số của đa thức, thường thuộc một tập số hoặc cấu trúc tương tự số nào đó. Trong bài viết này, giả sử các hệ số thuộc một [trường](https://en.wikipedia.org/wiki/Field_(mathematics)), tức là các phép cộng, trừ, nhân và chia (trừ phép chia cho $0$) đều được xác định và có tính chất tương tự các phép toán trên số thực.

Ví dụ điển hình là trường số dư modulo số nguyên tố $p$.

Để đơn giản, ta bỏ từ _một biến_, vì trong bài viết chỉ xét loại đa thức này. Khi ngữ cảnh đã rõ, ta cũng viết $A$ thay cho $A(x)$. Giả sử $a_n \neq 0$ hoặc $A(x)=0$.

!!! info "Định nghĩa"
	**Tích** của hai đa thức được định nghĩa bằng cách khai triển như một biểu thức số học:

	$$
	A(x) B(x) = \left(\sum\limits_{i=0}^n a_i x^i \right)\left(\sum\limits_{j=0}^m b_j x^j\right) = \sum\limits_{i,j} a_i b_j x^{i+j} = \sum\limits_{k=0}^{n+m} c_k x^k = C(x).
	$$

	Dãy hệ số $c_0, c_1, \dots, c_{n+m}$ của $C(x)$ được gọi là **tích chập** của $a_0, \dots, a_n$ và $b_0, \dots, b_m$.

!!! info "Định nghĩa"
	Bậc của đa thức $A$ với $a_n \neq 0$ được định nghĩa là $\deg A = n$.

	Để thống nhất, bậc của $A(x) = 0$ được định nghĩa là $\deg A = -\infty$.

Theo định nghĩa này, $\deg AB = \deg A + \deg B$ với mọi đa thức $A$ và $B$.

Tích chập là cơ sở để giải nhiều bài toán đếm.

!!! Example
	Có $n$ vật thuộc loại thứ nhất và $m$ vật thuộc loại thứ hai.

	Các vật thuộc loại thứ nhất có giá trị $a_1, \dots, a_n$, còn các vật thuộc loại thứ hai có giá trị $b_1, \dots, b_m$.

	Chọn một vật thuộc loại thứ nhất và một vật thuộc loại thứ hai. Có bao nhiêu cách để tổng giá trị bằng $k$?

??? hint "Lời giải"
	Xét tích $(x^{a_1} + \dots + x^{a_n})(x^{b_1} + \dots + x^{b_m})$. Khi khai triển, mỗi đơn thức tương ứng với một cặp $(a_i, b_j)$ và đóng góp vào hệ số của $x^{a_i+b_j}$. Nói cách khác, đáp án là hệ số của $x^k$ trong tích này.

!!! Example
	Gieo xúc xắc $6$ mặt $n$ lần rồi cộng kết quả. Xác suất để tổng bằng $k$ là bao nhiêu?

??? hint "Lời giải"
	Đáp án là số kết quả có tổng bằng $k$ chia cho tổng số kết quả, tức $6^n$.

	Có bao nhiêu kết quả có tổng bằng $k$? Với $n=1$, các kết quả được biểu diễn bởi đa thức $A(x) = x^1+x^2+\dots+x^6$.

	Với $n=2$, dùng cùng ý tưởng như ví dụ trên, ta thấy số kết quả được biểu diễn bởi đa thức $(x^1+x^2+\dots+x^6)^2$.

	Do đó, đáp án của bài toán là hệ số thứ $k$ của $(x^1+x^2+\dots+x^6)^n$ chia cho $6^n$.

Hệ số của $x^k$ trong đa thức $A(x)$ thường được ký hiệu gọn là $[x^k]A$.

### Chuỗi lũy thừa hình thức

!!! info "Định nghĩa"
	**Chuỗi lũy thừa hình thức** là tổng vô hạn $A(x) = a_0 + a_1 x + a_2 x^2 + \dots$, được xét mà không phụ thuộc vào tính hội tụ.

Nói cách khác, khi xét tổng chẳng hạn $1+\frac{1}{2}+\frac{1}{4}+\frac{1}{8}+\dots=2$, ta ngụ ý tổng _hội tụ_ về $2$ khi số số hạng tiến đến vô hạn. Ngược lại, chuỗi hình thức chỉ được xét thông qua các dãy hệ số tạo nên chúng.

!!! info "Định nghĩa"
	Tích của hai chuỗi lũy thừa hình thức $A(x)$ và $B(x)$ cũng được định nghĩa bằng cách khai triển như một biểu thức số học:

	$$
	A(x) B(x) = \left(\sum\limits_{i=0}^\infty a_i x^i \right)\left(\sum\limits_{j=0}^\infty b_j x^j\right) = \sum\limits_{i,j} a_i b_j x^{i+j} = \sum\limits_{k=0}^{\infty} c_k x^k = C(x),
	$$

	trong đó các hệ số $c_0, c_1, \dots$ được định nghĩa bằng các tổng hữu hạn:

	$$
	c_k = \sum\limits_{i=0}^k a_i b_{k-i}.
	$$

	Dãy $c_0, c_1, \dots$ cũng được gọi là **tích chập** của $a_0, a_1, \dots$ và $b_0, b_1, \dots$, mở rộng khái niệm này sang các dãy vô hạn.

Do đó, có thể xem đa thức là chuỗi lũy thừa hình thức có hữu hạn hệ số.

Chuỗi lũy thừa hình thức đóng vai trò quan trọng trong tổ hợp đếm, nơi chúng được nghiên cứu dưới dạng [hàm sinh](https://en.wikipedia.org/wiki/Generating_function) của nhiều dãy. Giải thích chi tiết về hàm sinh và trực giác phía sau nằm ngoài phạm vi bài viết; bạn đọc quan tâm có thể tham khảo [tại đây](https://codeforces.com/blog/entry/103979) để tìm hiểu ý nghĩa tổ hợp.

Ta chỉ nhắc ngắn gọn rằng nếu $A(x)$ và $B(x)$ là hàm sinh cho các dãy đếm một số đối tượng theo số “thành phần” của chúng (chẳng hạn đếm cây theo số đỉnh), thì tích $A(x) B(x)$ là hàm sinh cho các đối tượng có thể mô tả thành cặp gồm một đối tượng loại $A$ và một đối tượng loại $B$, được đếm theo tổng số “thành phần” trong cặp.

!!! Example
	Cho $A(x) = \sum\limits_{i=0}^\infty 2^i x^i$ là hàm sinh cho các gói đá, mỗi viên được tô một trong $2$ màu (nên có $2^i$ gói kích thước $i$), còn $B(x) = \sum\limits_{j=0}^{\infty} 3^j x^j$ là hàm sinh cho các gói đá, mỗi viên được tô một trong $3$ màu. Khi đó, $C(x) = A(x) B(x) = \sum\limits_{k=0}^\infty c_k x^k$ là hàm sinh cho các đối tượng mô tả bằng “hai gói đá, gói thứ nhất chỉ gồm đá loại $A$, gói thứ hai chỉ gồm đá loại $B$, tổng cộng có $k$ viên đá”, với số lượng là $c_k$.

Tương tự, một số hàm khác trên chuỗi lũy thừa hình thức cũng có cách diễn giải trực quan.

### Chia đa thức dài

Tương tự phép chia số nguyên, ta có thể định nghĩa phép chia dài trên đa thức.

!!! info "Định nghĩa"

	Với mọi đa thức $A$ và $B \neq 0$, có thể biểu diễn $A$ dưới dạng

	$$
	A = D \cdot B + R,~ \deg R < \deg B,
	$$

	trong đó $R$ được gọi là **số dư** của $A$ modulo $B$, còn $D$ được gọi là **thương**.

Gọi $\deg A = n$ và $\deg B = m$. Cách làm ngây thơ là chia dài: mỗi bước nhân $B$ với đơn thức $\frac{a_n}{b_m} x^{n - m}$ rồi trừ kết quả khỏi $A$, cho đến khi bậc của $A$ nhỏ hơn bậc của $B$. Phần còn lại của $A$ chính là số dư (đó cũng là nguồn gốc tên gọi), còn tổng các đa thức dùng để nhân với $B$ tạo thành thương.

!!! info "Định nghĩa"
	Nếu $A$ và $B$ có cùng số dư khi chia cho $C$, ta nói chúng **đồng dư** modulo $C$, ký hiệu:

	$$
	A \equiv B \pmod{C}.
	$$

Phép chia đa thức dài hữu ích nhờ nhiều tính chất quan trọng:

- $A$ là bội của $B$ khi và chỉ khi $A \equiv 0 \pmod B$.
- Suy ra $A \equiv B \pmod C$ khi và chỉ khi $A-B$ là bội của $C$.
- Đặc biệt, $A \equiv B \pmod{C \cdot D}$ suy ra $A \equiv B \pmod{C}$.
- Với mọi đa thức bậc nhất $x-r$, ta có $A(x) \equiv A(r) \pmod{x-r}$.
- Do đó, $A$ là bội của $x-r$ khi và chỉ khi $A(r)=0$.
- Với modulo $x^k$, ta có $A \equiv a_0 + a_1 x + \dots + a_{k-1} x^{k-1} \pmod{x^k}$.

Lưu ý, không thể định nghĩa phép chia dài một cách thích hợp cho chuỗi lũy thừa hình thức. Thay vào đó, với mọi $A(x)$ sao cho $a_0 \neq 0$, ta có thể định nghĩa chuỗi lũy thừa hình thức nghịch đảo $A^{-1}(x)$ thỏa $A(x) A^{-1}(x) = 1$. Từ đó có thể tính kết quả phép chia dài trên đa thức.

## Cài đặt cơ bản

Có thể tìm [cách cài đặt cơ bản](https://cp-algorithms.github.io/cp-algorithms-aux/cp-algo/math/poly.hpp) cho đại số đa thức tại đây.

Cài đặt hỗ trợ các phép toán thông thường và một số phương thức hữu ích khác. Lớp chính là `poly<T>`, biểu diễn đa thức có hệ số kiểu `T`.

Các phép toán `+`, `-`, `*`, `%` và `/` đều được hỗ trợ; `%` và `/` lần lượt là số dư và thương trong phép chia Euclid.

Ngoài ra còn có lớp `modular<m>` để thực hiện các phép toán trên số dư modulo số nguyên tố `m`.

Một số hàm hữu ích khác:

- `deriv()`: tính đạo hàm $P'(x)$ của $P(x)$.
- `integr()`: tính nguyên hàm $Q(x) = \int P(x)$ của $P(x)$ sao cho $Q(0)=0$.
- `inv(size_t n)`: tính $n$ hệ số đầu tiên của $P^{-1}(x)$ trong $O(n \log n)$.
- `log(size_t n)`: tính $n$ hệ số đầu tiên của $\ln P(x)$ trong $O(n \log n)$.
- `exp(size_t n)`: tính $n$ hệ số đầu tiên của $\exp P(x)$ trong $O(n \log n)$.
- `pow(size_t k, size_t n)`: tính $n$ hệ số đầu tiên của $P^{k}(x)$ trong $O(n \log nk)$.
- `deg()`: trả về bậc của $P(x)$.
- `lead()`: trả về hệ số của $x^{\deg P(x)}$.
- `resultant(poly<T> a, poly<T> b)`: tính resultant của $a$ và $b$ trong $O(|a| \cdot |b|)$.
- `bpow(T x, size_t n)`: tính $x^n$.
- `bpow(T x, size_t n, T m)`: tính $x^n \pmod{m}$.
- `chirpz(T z, size_t n)`: tính $P(1), P(z), P(z^2), \dots, P(z^{n-1})$ trong $O(n \log n)$.
- `vector<T> eval(vector<T> x)`: tính $P(x_1), \dots, P(x_n)$ trong $O(n \log^2 n)$.
- `poly<T> inter(vector<T> x, vector<T> y)`: nội suy đa thức từ các cặp $P(x_i) = y_i$ trong $O(n \log^2 n)$.
- Và một số hàm khác; hãy tự khám phá mã nguồn!

## Các phép toán

### Phép nhân

Phép toán cốt lõi là nhân hai đa thức. Cho hai đa thức $A$ và $B$:

$$A = a_0 + a_1 x + \dots + a_n x^n$$

$$B = b_0 + b_1 x + \dots + b_m x^m$$

Ta cần tính đa thức $C = A \cdot B$, được định nghĩa là

$$\boxed{C = \sum\limits_{i=0}^n \sum\limits_{j=0}^m a_i b_j x^{i+j}}  = c_0 + c_1 x + \dots + c_{n+m} x^{n+m}.$$

Có thể tính trong $O(n \log n)$ bằng [biến đổi Fourier nhanh](fft.md); gần như mọi phương pháp trong bài viết này đều dùng phép nhân làm thủ tục con.

### Chuỗi nghịch đảo

Nếu $A(0) \neq 0$, luôn tồn tại chuỗi lũy thừa hình thức vô hạn $A^{-1}(x) = q_0+q_1 x + q_2 x^2 + \dots$ sao cho $A^{-1} A = 1$. Việc tính $k$ hệ số đầu tiên của $A^{-1}$ (tức tính modulo $x^k$) thường hữu ích. Có hai cách chính để thực hiện.

#### Chia để trị

Thuật toán này được nhắc đến trong [bài viết của Schönhage](http://algo.inria.fr/seminars/sem00-01/schoenhage.pdf) và lấy cảm hứng từ [phương pháp Graeffe](https://en.wikipedia.org/wiki/Graeffe's_method). Ta biết với $B(x)=A(x)A(-x)$ thì $B(x)=B(-x)$, nghĩa là $B(x)$ là đa thức chẵn. Do đó, đa thức chỉ có các hệ số khác $0$ ở số mũ chẵn và có thể biểu diễn dưới dạng $B(x)=T(x^2)$. Từ đây, ta có phép biến đổi:

$$A^{-1}(x) \equiv \frac{1}{A(x)} \equiv \frac{A(-x)}{A(x)A(-x)} \equiv \frac{A(-x)}{T(x^2)} \pmod{x^k}$$

Lưu ý, có thể tính $T(x)$ bằng một phép nhân; sau đó ta chỉ cần nửa đầu các hệ số của chuỗi nghịch đảo của nó. Như vậy, bài toán ban đầu tính $A^{-1} \pmod{x^k}$ được quy về tính $T^{-1} \pmod{x^{\lceil k / 2 \rceil}}$.

Độ phức tạp của phương pháp này được ước lượng bởi

$$T(n) = T(n/2) + O(n \log n) = O(n \log n).$$

#### Thuật toán Sieveking–Kung

Quy trình tổng quát được trình bày ở đây gọi là nâng Hensel, xuất phát từ bổ đề Hensel. Ta sẽ xét kỹ hơn ở phần sau; trước mắt, tập trung vào cách giải riêng cho bài toán này. “Nâng” ở đây có nghĩa là bắt đầu với xấp xỉ $B_0=q_0=a_0^{-1}$, tức $A^{-1} \pmod x$, rồi lần lượt nâng từ $\bmod x^a$ lên $\bmod x^{2a}$.

Cho $B_k \equiv A^{-1} \pmod{x^a}$. Xấp xỉ tiếp theo phải thỏa $A B_{k+1} \equiv 1 \pmod{x^{2a}}$ và có thể viết $B_{k+1} = B_k + x^a C$. Từ đó:

$$A(B_k + x^{a}C) \equiv 1 \pmod{x^{2a}}.$$

Đặt $A B_k \equiv 1 + x^a D \pmod{x^{2a}}$, phương trình trên suy ra

$$x^a(D+AC) \equiv 0 \pmod{x^{2a}} \implies D \equiv -AC \pmod{x^a} \implies C \equiv -B_k D \pmod{x^a}.$$

Từ đó ta có công thức cuối cùng:

$$x^a C \equiv -B_k x^a D  \equiv B_k(1-AB_k) \pmod{x^{2a}} \implies \boxed{B_{k+1} \equiv B_k(2-AB_k) \pmod{x^{2a}}}$$

Bắt đầu từ $B_0 \equiv a_0^{-1} \pmod x$, ta tính dãy $B_k$ sao cho $AB_k \equiv 1 \pmod{x^{2^k}}$, với độ phức tạp

$$T(n) = T(n/2) + O(n \log n) = O(n \log n).$$

Thuật toán này có thể trông phức tạp hơn cách đầu, nhưng dựa trên lập luận thực tế vững chắc và có khả năng tổng quát hóa tốt khi nhìn từ một góc độ khác; nội dung này sẽ được giải thích ở phần sau.

### Phép chia Euclid

Xét hai đa thức $A(x)$ và $B(x)$ có bậc lần lượt là $n$ và $m$. Như đã nêu, có thể viết

$$A(x) = B(x) D(x) + R(x), \deg R < \deg B.$$

Giả sử $n \geq m$, khi đó $\deg D = n - m$ và $n-m+1$ hệ số đầu của $A$ không ảnh hưởng đến $R$. Điều này có nghĩa ta có thể khôi phục $D(x)$ từ $n-m+1$ hệ số lớn nhất của $A(x)$ và $B(x)$ bằng cách xem chúng như một hệ phương trình:

$$\begin{bmatrix} a_n \\ \vdots \\ a_{m+1} \\ a_{m} \end{bmatrix} = \begin{bmatrix}
b_m & \dots & 0 & 0 \\
\vdots & \ddots & \vdots & \vdots \\
\dots & \dots & b_m & 0 \\
\dots & \dots & b_{m-1} & b_m
\end{bmatrix} \begin{bmatrix}d_{n-m} \\ \vdots \\ d_1 \\ d_0\end{bmatrix}$$

Từ biểu thức này, ta thấy nếu định nghĩa các đa thức đảo ngược

$$A^R(x) = x^nA(x^{-1})= a_n + a_{n-1} x + \dots + a_0 x^n$$

$$B^R(x) = x^m B(x^{-1}) = b_m + b_{m-1} x + \dots + b_0 x^m$$

$$D^R(x) = x^{n-m}D(x^{-1}) = d_{n-m} + d_{n-m-1} x + \dots + d_0 x^{n-m}$$

thì hệ phương trình có thể viết lại thành

$$A^R(x) \equiv B^R(x) D^R(x) \pmod{x^{n-m+1}}.$$

Từ đó, ta khôi phục được duy nhất mọi hệ số của $D(x)$:

$$\boxed{D^R(x) \equiv A^R(x) (B^R(x))^{-1} \pmod{x^{n-m+1}}}$$

Sau đó, có thể tính $R(x)$ theo $R(x) = A(x) - B(x)D(x)$.

Lưu ý, ma trận trên là một [ma trận Toeplitz](https://en.wikipedia.org/wiki/Toeplitz_matrix) tam giác. Như ta thấy, giải một hệ phương trình tuyến tính với ma trận Toeplitz bất kỳ thực chất tương đương với nghịch đảo đa thức. Hơn nữa, ma trận nghịch đảo cũng là ma trận Toeplitz tam giác và các phần tử của nó chính là các hệ số của $(B^R(x))^{-1} \pmod{x^{n-m+1}}$.

## Tính hàm của đa thức

### Phương pháp Newton

Ta tổng quát hóa thuật toán Sieveking–Kung. Xét phương trình $F(P) = 0$, trong đó $P(x)$ là đa thức cần tìm còn $F(x)$ là hàm có giá trị là đa thức, được định nghĩa bởi

$$F(x) = \sum\limits_{i=0}^\infty \alpha_i (x-\beta)^i,$$

với $\beta$ là hằng số. Có thể chứng minh rằng nếu đưa vào biến hình thức mới $y$, ta biểu diễn được $F(x)$ dưới dạng

$$F(x) = F(y) + (x-y)F'(y) + (x-y)^2 G(x,y),$$

trong đó $F'(x)$ là chuỗi lũy thừa hình thức đạo hàm được định nghĩa bởi

$$F'(x) = \sum\limits_{i=0}^\infty (i+1)\alpha_{i+1}(x-\beta)^i,$$

còn $G(x, y)$ là một chuỗi lũy thừa hình thức nào đó theo $x$ và $y$. Kết quả này cho phép tìm nghiệm lặp.

Giả sử $F(Q_k) \equiv 0 \pmod{x^{a}}$. Ta cần tìm $Q_{k+1} \equiv Q_k + x^a C \pmod{x^{2a}}$ sao cho $F(Q_{k+1}) \equiv 0 \pmod{x^{2a}}$.

Thay $x = Q_{k+1}$ và $y=Q_k$ vào công thức trên, ta được

$$F(Q_{k+1}) \equiv F(Q_k) + (Q_{k+1} - Q_k) F'(Q_k) + (Q_{k+1} - Q_k)^2 G(x, y) \pmod x^{2a}.$$

Vì $Q_{k+1} - Q_k \equiv 0 \pmod{x^a}$, nên $(Q_{k+1} - Q_k)^2 \equiv 0 \pmod{x^{2a}}$. Do đó,

$$0 \equiv F(Q_{k+1}) \equiv F(Q_k) + (Q_{k+1} - Q_k) F'(Q_k) \pmod{x^{2a}}.$$

Công thức cuối cho ta giá trị của $Q_{k+1}$:

$$\boxed{Q_{k+1} = Q_k - \dfrac{F(Q_k)}{F'(Q_k)} \pmod{x^{2a}}}$$

Vì vậy, nếu biết cách nghịch đảo đa thức và tính $F(Q_k)$, ta có thể tìm $n$ hệ số của $P$ với độ phức tạp

$$T(n) = T(n/2) + f(n),$$

trong đó $f(n)$ là thời gian cần để tính $F(Q_k)$ và $F'(Q_k)^{-1}$, thường là $O(n \log n)$.

Quy tắc lặp trên được gọi là [phương pháp Newton](https://en.wikipedia.org/wiki/Newton%27s_method) trong giải tích số.

#### Bổ đề Hensel

Như đã đề cập, kết quả này được gọi tổng quát và hình thức là [bổ đề Hensel](https://en.wikipedia.org/wiki/Hensel%27s_lemma); thực tế, nó còn áp dụng rộng hơn khi làm việc với một dãy vành lồng nhau. Trong trường hợp cụ thể này, ta làm việc với dãy số dư đa thức modulo $x$, $x^2$, $x^3$, v.v.

Một ví dụ khác mà phép nâng Hensel có thể hữu ích là [số $p$-adic](https://en.wikipedia.org/wiki/P-adic_number), trong đó ta làm việc với dãy số dư nguyên modulo $p$, $p^2$, $p^3$, v.v. Chẳng hạn, có thể dùng phương pháp Newton để tìm mọi [số tự đồng dạng](https://en.wikipedia.org/wiki/Automorphic_number) (bình phương của số kết thúc bằng chính số đó) trong một cơ số cho trước. Bài toán này được dành làm bài tập cho bạn đọc. Có thể thử giải [bài này](https://acm.timus.ru/problem.aspx?space=1&num=1698) để kiểm tra lời giải với cơ số $10$.

### Logarit

Với hàm $\ln P(x)$, ta biết:

$$
\boxed{(\ln P(x))' = \dfrac{P'(x)}{P(x)}}
$$

Do đó, có thể tính $n$ hệ số của $\ln P(x)$ trong $O(n \log n)$.

### Chuỗi nghịch đảo

Có thể suy ra công thức của $A^{-1}$ bằng phương pháp Newton.
Xét phương trình $A=Q^{-1}$, khi đó:

$$F(Q) = Q^{-1} - A$$

$$F'(Q) = -Q^{-2}$$

$$\boxed{Q_{k+1} \equiv Q_k(2-AQ_k) \pmod{x^{2^{k+1}}}}$$

### Hàm mũ

Hãy tính $e^{P(x)}=Q(x)$. Ta cần có $\ln Q = P$, do đó:

$$F(Q) = \ln Q - P$$

$$F'(Q) = Q^{-1}$$

$$\boxed{Q_{k+1} \equiv Q_k(1 + P - \ln Q_k) \pmod{x^{2^{k+1}}}}$$

### Lũy thừa bậc $k$ { data-toc-label="k-th power" }

Bây giờ ta cần tính $P^k(x)=Q$. Có thể dùng công thức:

$$Q = \exp\left[k \ln P(x)\right]$$

Lưu ý, chỉ tính đúng được logarit và hàm mũ nếu tìm được một giá trị khởi tạo $Q_0$.

Để tìm giá trị này, cần tính logarit hoặc hàm mũ của hệ số tự do của đa thức.

Tuy nhiên, cách hợp lý duy nhất là dùng $P(0)=1$ với $Q = \ln P$ để $Q(0)=0$, hoặc $P(0)=0$ với $Q = e^P$ để $Q(0)=1$.

Vì vậy, chỉ có thể dùng công thức trên khi $P(0) = 1$. Nếu không, viết $P(x) = \alpha x^t T(x)$ với $T(0)=1$, ta có:

$$\boxed{P^k(x) = \alpha^kx^{kt} \exp[k \ln T(x)]}$$

Lưu ý, ta cũng có thể tính một căn bậc $k$ nào đó của đa thức nếu tính được $\sqrt[k]{\alpha}$, chẳng hạn khi $\alpha=1$.

## Tính giá trị và nội suy

### Biến đổi Chirp-z

Trong trường hợp cụ thể cần tính đa thức tại các điểm $x_r = z^{2r}$, ta có thể làm như sau:

$$A(z^{2r}) = \sum\limits_{k=0}^n a_k z^{2kr}$$

Thay $2kr = r^2+k^2-(r-k)^2$ vào, ta viết lại tổng thành:

$$\boxed{A(z^{2r}) = z^{r^2}\sum\limits_{k=0}^n (a_k z^{k^2}) z^{-(r-k)^2}}$$

Bỏ qua thừa số $z^{r^2}$, biểu thức này là tích chập của hai dãy $u_k = a_k z^{k^2}$ và $v_k = z^{-k^2}$.

Lưu ý, ở đây $u_k$ có chỉ số từ $0$ đến $n$, còn $v_k$ có chỉ số từ $-n$ đến $m$, trong đó $m$ là lũy thừa lớn nhất của $z$ cần tính.

Nếu cần tính đa thức tại các điểm $x_r = z^{2r+1}$, có thể quy về bài toán trước bằng phép biến đổi $a_k \to a_k z^k$.

Ta thu được thuật toán $O(n \log n)$ để tính giá trị tại các lũy thừa của $z$; nhờ đó có thể tính DFT với kích thước không phải lũy thừa của $2$.

Một nhận xét khác là $kr = \binom{k+r}{2} - \binom{k}{2} - \binom{r}{2}$. Do đó:

$$\boxed{A(z^r) = z^{-\binom{r}{2}}\sum\limits_{k=0}^n \left(a_k z^{-\binom{k}{2}}\right)z^{\binom{k+r}{2}}}$$

Hệ số của $x^{n+r}$ trong tích hai đa thức $A_0(x) = \sum\limits_{k=0}^n a_{n-k}z^{-\binom{n-k}{2}}x^k$ và $A_1(x) = \sum\limits_{k\geq 0}z^{\binom{k}{2}}x^k$ bằng $z^{\binom{r}{2}}A(z^r)$. Có thể dùng công thức $z^{\binom{k+1}{2}}=z^{\binom{k}{2}+k}$ để tính các hệ số của $A_0(x)$ và $A_1(x)$.

### Tính giá trị tại nhiều điểm

Giả sử cần tính $A(x_1), \dots, A(x_n)$. Như đã nêu, $A(x) \equiv A(x_i) \pmod{x-x_i}$. Vì vậy, ta có thể làm như sau:

1. Tính cây đoạn sao cho tại đoạn $[l,r)$ lưu tích $P_{l, r}(x) = (x-x_l)(x-x_{l+1})\dots(x-x_{r-1})$.
2. Bắt đầu tại nút gốc với $l=1$ và $r=n+1$. Đặt $m=\lfloor(l+r)/2\rfloor$. Đi xuống đoạn $[l,m)$ cùng đa thức $A(x) \pmod{P_{l,m}(x)}$.
3. Bước này đệ quy tính $A(x_l), \dots, A(x_{m-1})$. Sau đó thực hiện tương tự với đoạn $[m,r)$ và $A(x) \pmod{P_{m,r}(x)}$.
4. Ghép kết quả từ lời gọi đệ quy thứ nhất và thứ hai rồi trả về.

Toàn bộ quy trình có độ phức tạp $O(n \log^2 n)$.

### Nội suy

Có công thức trực tiếp của Lagrange để nội suy đa thức từ tập các cặp $(x_i, y_i)$:

$$\boxed{A(x) = \sum\limits_{i=1}^n y_i \prod\limits_{j \neq i}\dfrac{x-x_j}{x_i - x_j}}$$

Tính trực tiếp công thức này khá khó, nhưng có thể tính trong $O(n \log^2 n)$ bằng phương pháp chia để trị.

Xét $P(x) = (x-x_1)\dots(x-x_n)$. Để tính các mẫu số trong biểu thức của $A(x)$, ta cần tính các tích:

$$
P_i = \prod\limits_{j \neq i} (x_i-x_j)
$$

Nhưng nếu xét đạo hàm $P'(x)$, ta thấy $P'(x_i) = P_i$. Vì vậy, có thể tính các giá trị $P_i$ bằng thuật toán tính giá trị tại nhiều điểm trong $O(n \log^2 n)$.

Tiếp theo, xét thuật toán đệ quy trên cùng cây đoạn như trong bài toán tính giá trị tại nhiều điểm. Thuật toán bắt đầu ở các lá với giá trị $\dfrac{y_i}{P_i}$.

Khi quay lui từ đệ quy, ta ghép kết quả của nút con trái và phải theo công thức $A_{l,r} = A_{l,m}P_{m,r} + P_{l,m} A_{m,r}$.

Khi quay lui đến nút gốc, ta thu được chính xác $A(x)$. Toàn bộ quy trình cũng có độ phức tạp $O(n \log^2 n)$.

## Ước chung lớn nhất và resultant

Giả sử cho hai đa thức $A(x) = a_0 + a_1 x + \dots + a_n x^n$ và $B(x) = b_0 + b_1 x + \dots + b_m x^m$.

Gọi $\lambda_0, \dots, \lambda_n$ là các nghiệm của $A(x)$ và $\mu_0, \dots, \mu_m$ là các nghiệm của $B(x)$, tính cả bội số.

Ta muốn biết $A(x)$ và $B(x)$ có nghiệm chung hay không. Có hai cách tiếp cận liên hệ với nhau.

### Thuật toán Euclid

Về thuật toán này, ta đã có một [bài viết riêng](euclid-algorithm.md). Với một miền tùy ý, có thể viết thuật toán Euclid đơn giản như sau:

```cpp
template<typename T>
T gcd(const T &a, const T &b) {
	return b == T(0) ? a : gcd(b, a % b);
}
```

Có thể chứng minh rằng với các đa thức $A(x)$ và $B(x)$, thuật toán chạy trong $O(nm)$.

### Resultant

Ta tính tích $A(\mu_0)\cdots A(\mu_m)$. Tích này bằng $0$ khi và chỉ khi có một $\mu_i$ là nghiệm của $A(x)$.

Để biểu thức đối xứng, ta cũng nhân với $b_m^n$ rồi viết lại tích dưới dạng:

$$\boxed{\mathcal{R}(A, B) = b_m^n\prod\limits_{j=0}^m A(\mu_j) = b_m^n a_m^n \prod\limits_{i=0}^n \prod\limits_{j=0}^m (\mu_j - \lambda_i)= (-1)^{mn}a_n^m \prod\limits_{i=0}^n B(\lambda_i)}$$

Giá trị được định nghĩa ở trên gọi là **resultant** của hai đa thức $A(x)$ và $B(x)$. Từ định nghĩa, có thể suy ra các tính chất sau:

1. $\mathcal R(A, B) = (-1)^{nm} \mathcal R(B, A)$.
2. $\mathcal R(A, B)= a_n^m b_m^n$ khi $n=0$ hoặc $m=0$.
3. Nếu $b_m=1$ thì $\mathcal R(A - CB, B) = \mathcal R(A, B)$ với đa thức $C(x)$ bất kỳ và $n,m \geq 1$.
4. Từ đó suy ra $\mathcal R(A, B) = b_m^{\deg(A) - \deg(A-CB)}\mathcal R(A - CB, B)$ với $A(x)$, $B(x)$, $C(x)$ bất kỳ.

Điều đáng chú ý là resultant của hai đa thức luôn thuộc cùng vành với các hệ số của chúng!

Các tính chất này cũng cho phép tính resultant đồng thời với thuật toán Euclid, với độ phức tạp $O(nm)$.

```cpp
template<typename T>
T resultant(poly<T> a, poly<T> b) {
	if(b.is_zero()) {
		return 0;
	} else if(b.deg() == 0) {
		return bpow(b.lead(), a.deg());
	} else {
		int pw = a.deg();
		a %= b;
		pw -= a.deg();
		base mul = bpow(b.lead(), pw) * base((b.deg() & a.deg() & 1) ? -1 : 1);
		base ans = resultant(b, a);
		return ans * mul;
	}
}
```

### Thuật toán half-GCD

Có một cách tính GCD và resultant với độ phức tạp $O(n \log^2 n)$.

Quy trình này thực hiện một phép biến đổi tuyến tính $2 \times 2$, ánh xạ cặp đa thức $a(x), b(x)$ thành cặp $c(x), d(x)$ sao cho $\deg d(x) \leq \frac{\deg a(x)}{2}$. Nếu cài đặt cẩn thận, có thể tính half-GCD của một cặp đa thức bất kỳ với nhiều nhất $2$ lời gọi đệ quy trên các đa thức có kích thước nhỏ hơn ít nhất $2$ lần.

Các chi tiết cụ thể của thuật toán khá dài, nhưng có thể xem cách cài đặt trong thư viện, ở hàm `half_gcd`.

Sau khi cài đặt half-GCD, có thể áp dụng lặp lại cho các đa thức cho đến khi thu được cặp $\gcd(a, b)$ và $0$.

## Bài tập

- [CodeChef - RNG](https://www.codechef.com/problems/RNG)
- [CodeForces - Basis Change](https://codeforces.com/gym/102129/problem/D)
- [CodeForces - Permutant](https://codeforces.com/gym/102129/problem/G)
- [CodeForces - Medium Hadron Collider](https://codeforces.com/gym/102129/problem/C)
