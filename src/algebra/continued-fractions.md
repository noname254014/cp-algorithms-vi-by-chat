---
tags:
  - Original
---

<!--?title Continued fractions -->
# Liên phân số { #continued-fractions }

**Liên phân số** là cách biểu diễn một số thực dưới dạng một dãy số hữu tỷ hội tụ đặc biệt. Chúng hữu ích trong lập trình thi đấu vì dễ tính và có thể dùng hiệu quả để tìm xấp xỉ hữu tỷ tốt nhất của số thực đang xét (trong tất cả các số có mẫu không vượt quá một giá trị cho trước).

Ngoài ra, liên phân số liên hệ chặt chẽ với thuật toán Euclid, nhờ đó hữu ích trong nhiều bài toán số học.

## Biểu diễn liên phân số { #continued-fraction-representation }

!!! info "Định nghĩa"
    Cho $a_0, a_1, \dots, a_k \in \mathbb Z$ và $a_1, a_2, \dots, a_k \geq 1$. Khi đó biểu thức

    $$r=a_0 + \frac{1}{a_1 + \frac{1}{\dots + \frac{1}{a_k}}},$$

    được gọi là **biểu diễn liên phân số** của số hữu tỷ $r$, ký hiệu gọn là $r=[a_0;a_1,a_2,\dots,a_k]$.

??? example "Ví dụ"
    Cho $r = \frac{5}{3}$. Có hai cách biểu diễn số này thành liên phân số:

    $$
    \begin{align}
    r = [1;1,1,1] &= 1+\frac{1}{1+\frac{1}{1+\frac{1}{1}}},\\
    r = [1;1,2] &= 1+\frac{1}{1+\frac{1}{2}}.
    \end{align}
    $$

Có thể chứng minh rằng mọi số hữu tỷ đều có đúng $2$ cách biểu diễn thành liên phân số:

$$r = [a_0;a_1,\dots,a_k,1] = [a_0;a_1,\dots,a_k+1].$$

Hơn nữa, độ dài $k$ của liên phân số như vậy được đánh giá là $k = O(\log \min(p, q))$ với $r=\frac{p}{q}$.

Lý do sẽ rõ khi ta đi vào chi tiết cách xây dựng liên phân số.

!!! info "Định nghĩa"
    Cho $a_0,a_1,a_2, \dots$ là dãy số nguyên sao cho $a_1, a_2, \dots \geq 1$. Đặt $r_k = [a_0; a_1, \dots, a_k]$. Khi đó biểu thức

    $$r = a_0 + \frac{1}{a_1 + \frac{1}{a_2+\dots}} = \lim\limits_{k \to \infty} r_k.$$

    được gọi là **biểu diễn liên phân số** của số vô tỷ $r$, ký hiệu gọn là $r = [a_0;a_1,a_2,\dots]$.

Lưu ý rằng với $r=[a_0;a_1,\dots]$ và số nguyên $k$, ta có $r+k = [a_0+k; a_1, \dots]$.

Một nhận xét quan trọng khác: $\frac{1}{r}=[0;a_0, a_1, \dots]$ khi $a_0 > 0$ và $\frac{1}{r} = [a_1; a_2, \dots]$ khi $a_0 = 0$.

!!! info "Định nghĩa"
    Trong định nghĩa trên, các số hữu tỷ $r_0, r_1, r_2, \dots$ được gọi là các **giản phân** (convergent) của $r$.

    Tương ứng, mỗi $r_k = [a_0; a_1, \dots, a_k] = \frac{p_k}{q_k}$ được gọi là **giản phân** thứ $k$ của $r$.

??? example "Ví dụ"
    Xét $r = [1; 1, 1, 1, \dots]$. Có thể chứng minh bằng quy nạp rằng $r_k = \frac{F_{k+2}}{F_{k+1}}$, trong đó $F_k$ là dãy Fibonacci định nghĩa bởi $F_0 = 0$, $F_1 = 1$ và $F_{k} = F_{k-1} + F_{k-2}$. Theo công thức Binet,

    $$r_k = \frac{\phi^{k+2} - \psi^{k+2}}{\phi^{k+1} - \psi^{k+1}},$$

    trong đó $\phi = \frac{1+\sqrt{5}}{2} \approx 1.618$ là tỷ lệ vàng và $\psi = \frac{1-\sqrt{5}}{2} = -\frac{1}{\phi} \approx -0.618$. Do đó,

    $$r = 1+\frac{1}{1+\frac{1}{1+\dots}}=\lim\limits_{k \to \infty} r_k = \phi = \frac{1+\sqrt{5}}{2}.$$

    Lưu ý rằng trong trường hợp cụ thể này, một cách khác để tìm $r$ là giải phương trình

    $$r = 1+\frac{1}{r} \implies r^2 = r + 1. $$


!!! info "Định nghĩa"
    Cho $r_k = [a_0; a_1, \dots, a_{k-1}, a_k]$. Các số $[a_0; a_1, \dots, a_{k-1}, t]$ với $1 \leq t \leq a_k$ được gọi là các **giản phân trung gian** (semiconvergent).

    Ta thường gọi các giản phân (trung gian) lớn hơn $r$ là giản phân (trung gian) **trên**, còn các giản phân (trung gian) nhỏ hơn $r$ là giản phân (trung gian) **dưới**.

!!! info "Định nghĩa"
    Bổ sung cho các giản phân, ta định nghĩa các **[thương đầy đủ](https://en.wikipedia.org/wiki/Complete_quotient)** (complete quotient) là $s_k = [a_k; a_{k+1}, a_{k+2}, \dots]$.

    Tương ứng, ta gọi riêng $s_k$ là thương đầy đủ thứ $k$ của $r$.

Từ các định nghĩa trên có thể suy ra $s_k \geq 1$ với $k \geq 1$.

Coi $[a_0; a_1, \dots, a_k]$ là một biểu thức đại số hình thức và cho phép thay $a_i$ bằng số thực tùy ý, ta được

$$r = [a_0; a_1, \dots, a_{k-1}, s_k].$$

Đặc biệt, $r = [s_0] = s_0$. Mặt khác, ta có thể viết $s_k$ dưới dạng

$$s_k = [a_k; s_{k+1}] = a_k + \frac{1}{s_{k+1}},$$

nghĩa là từ $s_k$ ta tính được $a_k = \lfloor s_k \rfloor$ và $s_{k+1} = (s_k - a_k)^{-1}$.

Dãy $a_0, a_1, \dots$ được xác định đầy đủ trừ khi $s_k=a_k$, điều chỉ xảy ra khi $r$ là số hữu tỷ.

Vậy biểu diễn liên phân số của mọi số vô tỷ $r$ là duy nhất.

### Cài đặt { #implementation }

Trong các đoạn mã, ta chủ yếu giả sử liên phân số hữu hạn.

Từ $s_k$, bước chuyển sang $s_{k+1}$ có dạng

$$s_k =\left\lfloor s_k \right\rfloor + \frac{1}{s_{k+1}}.$$

Từ biểu thức này, thương đầy đủ tiếp theo $s_{k+1}$ là

$$s_{k+1} = \left(s_k-\left\lfloor s_k\right\rfloor\right)^{-1}.$$

Với $s_k=\frac{p}{q}$ điều đó nghĩa là

$$
s_{k+1} = \left(\frac{p}{q}-\left\lfloor \frac{p}{q} \right\rfloor\right)^{-1} = \frac{q}{p-q\cdot \lfloor \frac{p}{q} \rfloor} = \frac{q}{p \bmod q}.
$$

Như vậy, việc tính biểu diễn liên phân số của $r=\frac{p}{q}$ đi theo đúng các bước của thuật toán Euclid trên $p$ và $q$.

Từ đó cũng suy ra $\gcd(p_k, q_k) = 1$ với $\frac{p_k}{q_k} = [a_0; a_1, \dots, a_k]$. Vậy các giản phân luôn tối giản.

=== "C++"
    ```cpp
    auto fraction(int p, int q) {
        vector<int> a;
        while(q) {
            a.push_back(p / q);
            tie(p, q) = make_pair(q, p % q);
        }
        return a;
    }
    ```
=== "Python"
    ```py
    def fraction(p, q):
        a = []
        while q:
            a.append(p // q)
            p, q = q, p % q
        return a
    ```

## Các kết quả chính { #key-results }

Để tạo động lực tìm hiểu sâu hơn về liên phân số, dưới đây là một số tính chất then chốt.

??? note "Công thức truy hồi"
    Với các giản phân $r_k = \frac{p_k}{q_k}$, ta có công thức truy hồi sau, cho phép tính chúng nhanh:
    
    $$\frac{p_k}{q_k}=\frac{a_k p_{k-1} + p_{k-2}}{a_k q_{k-1} + q_{k-2}},$$
    
    trong đó $\frac{p_{-1}}{q_{-1}}=\frac{1}{0}$ và $\frac{p_{-2}}{q_{-2}}=\frac{0}{1}$.

??? note "Độ lệch"
    Độ lệch của $r_k = \frac{p_k}{q_k}$ so với $r$ nói chung được đánh giá bởi
    
    $$\left|\frac{p_k}{q_k}-r\right| \leq \frac{1}{q_k q_{k+1}} \leq \frac{1}{q_k^2}.$$
    
    Nhân cả hai vế với $q_k$, ta được đánh giá khác:
    
    $$|p_k - q_k r| \leq \frac{1}{q_{k+1}}.$$

    Từ công thức truy hồi trên suy ra $q_k$ tăng ít nhất nhanh như dãy Fibonacci.

    Hình dưới minh họa cách các giản phân $r_k$ tiến đến $r=\frac{1+\sqrt 5}{2}$:

    ![](https://upload.wikimedia.org/wikipedia/commons/b/b4/Golden_ration_convergents.svg)

    $r=\frac{1+\sqrt 5}{2}$ được vẽ bằng đường chấm xanh. Các giản phân chỉ số lẻ tiến đến nó từ phía trên, còn các giản phân chỉ số chẵn tiến đến từ phía dưới.

??? note "Bao lồi điểm nguyên"
    Xét bao lồi của các điểm nằm phía trên và phía dưới đường thẳng $y=rx$.
    
    Các giản phân chỉ số lẻ $(q_k;p_k)$ là đỉnh của bao trên, còn các giản phân chỉ số chẵn $(q_k;p_k)$ là đỉnh của bao dưới.
    
    Mọi điểm nguyên trên hai bao đều có dạng $(q;p)$ sao cho
    
    $$\frac{p}{q} = \frac{tp_{k-1} + p_{k-2}}{tq_{k-1} + q_{k-2}}$$
    
    với $0 \leq t \leq a_k$ nguyên. Nói cách khác, tập các điểm nguyên trên hai bao ứng với tập các giản phân trung gian.

    Hình dưới cho thấy các giản phân và giản phân trung gian (các điểm xám ở giữa) của $r=\frac{9}{7}$.

    <!-- vi:them -->
    > **Ghi chú của người dịch:** Bài gốc không nhất quán: cùng hình này được ghi là của $r=\frac{7}{9}$ ở mục diễn giải hình học phía dưới.
    <!-- /vi:them -->

    ![](https://upload.wikimedia.org/wikipedia/commons/9/92/Continued_convergents_geometry.svg)

??? note "Xấp xỉ tốt nhất"
    Gọi $\frac{p}{q}$ là phân số làm cực tiểu $\left|r-\frac{p}{q}\right|$ với điều kiện $q \leq x$, với $x$ nào đó.
    
    Khi đó $\frac{p}{q}$ là một giản phân trung gian của $r$.

Tính chất cuối này cho phép tìm xấp xỉ hữu tỷ tốt nhất của $r$ bằng cách kiểm tra các giản phân trung gian của nó.

Phần dưới giải thích thêm, kèm một chút trực giác và cách hiểu cho các tính chất này.

## Giản phân { #convergents }

Ta xem xét kỹ hơn các giản phân đã định nghĩa ở trên. Với $r=[a_0, a_1, a_2, \dots]$, các giản phân của nó là

\begin{gather}
r_0=[a_0],\\r_1=[a_0, a_1],\\ \dots,\\ r_k=[a_0, a_1, \dots, a_k].
\end{gather}

Giản phân là khái niệm cốt lõi của liên phân số, nên việc nghiên cứu tính chất của chúng rất quan trọng.

Với số $r$, giản phân thứ $k$ của nó $r_k = \frac{p_k}{q_k}$ có thể tính bởi

$$r_k = \frac{P_k(a_0,a_1,\dots,a_k)}{P_{k-1}(a_1,\dots,a_k)} = \frac{a_k p_{k-1} + p_{k-2}}{a_k q_{k-1} + q_{k-2}},$$

trong đó $P_k(a_0,\dots,a_k)$ là [continuant](https://en.wikipedia.org/wiki/Continuant_(mathematics)), một đa thức nhiều biến định nghĩa bởi

$$P_k(x_0,x_1,\dots,x_k) = \det \begin{bmatrix}
x_k & 1 & 0 & \dots & 0 \\
-1 & x_{k-1} & 1 & \dots & 0 \\
0 & -1 & x_2 & . & \vdots \\
\vdots & \vdots & . & \ddots & 1 \\
0 & 0 & \dots & -1 & x_0
\end{bmatrix}_{\textstyle .}$$

Như vậy, $r_k$ là một [mediant](https://en.wikipedia.org/wiki/Mediant_(mathematics)) có trọng số của $r_{k-1}$ và $r_{k-2}$.

<!-- vi:them -->
> **Ghi chú của người dịch:** Trong ma trận trên, phần tử $x_2$ ở hàng ba đúng ra là $x_{k-2}$ (lỗi có sẵn trong bản gốc).
<!-- /vi:them -->

Để thống nhất, ta định nghĩa thêm hai giản phân $r_{-1} = \frac{1}{0}$ và $r_{-2} = \frac{0}{1}$.

??? hint "Giải thích chi tiết"

    Tử số và mẫu số của $r_k$ có thể xem là các đa thức nhiều biến theo $a_0, a_1, \dots, a_k$:

    $$r_k = \frac{P_k(a_0, a_1, \dots, a_k)}{Q_k(a_0,a_1, \dots, a_k)}.$$

    Từ định nghĩa giản phân,

    $$r_k = a_0 + \frac{1}{[a_1;a_2,\dots, a_k]}= a_0 + \frac{Q_{k-1}(a_1, \dots, a_k)}{P_{k-1}(a_1, \dots, a_k)} = \frac{a_0 P_{k-1}(a_1, \dots, a_k) + Q_{k-1}(a_1, \dots, a_k)}{P_{k-1}(a_1, \dots, a_k)}.$$

    Từ đó suy ra $Q_k(a_0, \dots, a_k) = P_{k-1}(a_1, \dots, a_k)$. Điều này cho hệ thức

    $$P_k(a_0, \dots, a_k) = a_0 P_{k-1}(a_1, \dots, a_k) + P_{k-2}(a_2, \dots, a_k).$$

    Ban đầu, $r_0 = \frac{a_0}{1}$ và $r_1 = \frac{a_0 a_1 + 1}{a_1}$, do đó

    $$\begin{align}P_0(a_0)&=a_0,\\ P_1(a_0, a_1) &= a_0 a_1 + 1.\end{align}$$

    Để thống nhất, ta quy ước $P_{-1} = 1$ và $P_{-2}=0$, đồng thời coi một cách hình thức $r_{-1} = \frac{1}{0}$ và $r_{-2}=\frac{0}{1}$.

    Từ giải tích số, ta biết rằng định thức của một ma trận ba đường chéo bất kỳ

    $$T_k = \det \begin{bmatrix}
    a_0 & b_0 & 0 & \dots & 0 \\
    c_0 & a_1 & b_1 & \dots & 0 \\
    0 & c_1 & a_2 & . & \vdots \\
    \vdots & \vdots & . & \ddots & c_{k-1} \\
    0 & 0 & \dots & b_{k-1} & a_k
    \end{bmatrix}$$

    tính được bằng công thức đệ quy $T_k = a_k T_{k-1} - b_{k-1} c_{k-1} T_{k-2}$. So sánh với $P_k$, ta được biểu thức trực tiếp

    $$P_k = \det \begin{bmatrix}
    x_k & 1 & 0 & \dots & 0 \\
    -1 & x_{k-1} & 1 & \dots & 0 \\
    0 & -1 & x_2 & . & \vdots \\
    \vdots & \vdots & . & \ddots & 1 \\
    0 & 0 & \dots & -1 & x_0
    \end{bmatrix}_{\textstyle .}$$

    Đa thức này còn được gọi là [continuant](https://en.wikipedia.org/wiki/Continuant_(mathematics)) vì liên hệ chặt chẽ với liên phân số. Continuant không đổi nếu đảo ngược dãy trên đường chéo chính. Điều này cho một công thức khác để tính nó:

    $$P_k(a_0, \dots, a_k) = a_k P_{k-1}(a_0, \dots, a_{k-1}) + P_{k-2}(a_0, \dots, a_{k-2}).$$

### Cài đặt { #implementation_1 }

Ta tính các giản phân dưới dạng hai dãy $p_{-2}, p_{-1}, p_0, p_1, \dots, p_k$ và $q_{-2}, q_{-1}, q_0, q_1, \dots, q_k$:

=== "C++"
    ```cpp
    auto convergents(vector<int> a) {
        vector<int> p = {0, 1};
        vector<int> q = {1, 0};
        for(auto it: a) {
            p.push_back(p[p.size() - 1] * it + p[p.size() - 2]);
            q.push_back(q[q.size() - 1] * it + q[q.size() - 2]);
        }
        return make_pair(p, q);
    }
    ```
=== "Python"
    ```py
    def convergents(a):
        p = [0, 1]
        q = [1, 0]
        for it in a:
            p.append(p[-1]*it + p[-2])
            q.append(q[-1]*it + q[-2])
        return p, q
    ```

## Cây của các liên phân số { #trees-of-continued-fractions }

Có hai cách chính để gộp mọi liên phân số vào các cấu trúc cây hữu ích.

### Cây Stern-Brocot { #stern-brocot-tree }

[Cây Stern-Brocot](../others/stern_brocot_tree_farey_sequences.md) là một cây tìm kiếm nhị phân chứa mọi số hữu tỷ dương phân biệt.

Cây có dạng như sau:

<figure>
<img src="https://upload.wikimedia.org/wikipedia/commons/3/37/SternBrocotTree.svg">
<figcaption>
<a href="https://commons.wikimedia.org/wiki/File:SternBrocotTree.svg">Hình ảnh</a> của <a href="https://commons.wikimedia.org/wiki/User:Aaron_Rotenberg">Aaron Rotenberg</a> được cấp phép theo <a href="https://creativecommons.org/licenses/by-sa/3.0/deed.en">CC BY-SA 3.0</a>
</figcaption>
</figure>

Các phân số $\frac{0}{1}$ và $\frac{1}{0}$ được giữ một cách "ảo" tương ứng ở bên trái và bên phải của cây.

Khi đó phân số tại một nút là mediant $\frac{a+c}{b+d}$ của hai phân số $\frac{a}{b}$ và $\frac{c}{d}$ phía trên nó.

Công thức truy hồi $\frac{p_k}{q_k}=\frac{a_k p_{k-1} + p_{k-2}}{a_k q_{k-1} + q_{k-2}}$ cho thấy biểu diễn liên phân số mã hóa đường đi đến $\frac{p_k}{q_k}$ trong cây. Để tìm $[a_0; a_1, \dots, a_{k}, 1]$, ta đi $a_0$ bước sang phải, $a_1$ bước sang trái, $a_2$ bước sang phải, cứ thế đến $a_k$.

Cha của $[a_0; a_1, \dots, a_k,1]$ khi đó là phân số thu được bằng cách lùi một bước theo hướng đi cuối cùng.

Nói cách khác, đó là $[a_0; a_1, \dots, a_k-1,1]$ khi $a_k > 1$ và $[a_0; a_1, \dots, a_{k-1}, 1]$ khi $a_k = 1$.

Vậy hai con của $[a_0; a_1, \dots, a_k, 1]$ là $[a_0; a_1, \dots, a_k+1, 1]$ và $[a_0; a_1, \dots, a_k, 1, 1]$.

Ta đánh chỉ số cây Stern-Brocot. Đỉnh gốc mang chỉ số $1$. Với đỉnh $v$, chỉ số con trái được lập bằng cách đổi bit dẫn đầu của $v$ từ $1$ thành $10$, còn con phải thì đổi bit dẫn đầu từ $1$ thành $11$:

<figure><img src="https://upload.wikimedia.org/wikipedia/commons/1/18/Stern-brocot-index.svg" width="500px"/></figure>

Với cách đánh chỉ số này, biểu diễn liên phân số của một số hữu tỷ chính là [mã hóa độ dài loạt](https://en.wikipedia.org/wiki/Run-length_encoding) (run-length encoding) của chỉ số nhị phân của nó.

Với $\frac{5}{2} = [2;2] = [2;1,1]$, chỉ số của nó là $1011_2$ và mã hóa độ dài loạt, xét các bit theo thứ tự tăng dần, là $[2;1,1]$.

Một ví dụ khác là $\frac{2}{5} = [0;2,2]=[0;2,1,1]$, có chỉ số $1100_2$ và mã hóa độ dài loạt đúng là $[0;2,2]$.

Đáng chú ý, cây Stern-Brocot thực chất là một [treap](../data_structures/treap.md). Nghĩa là nó là cây tìm kiếm nhị phân theo $\frac{p}{q}$, đồng thời là heap theo cả $p$ lẫn $q$.

!!! example "So sánh các liên phân số"
    Cho $A=[a_0; a_1, \dots, a_n]$ và $B=[b_0; b_1, \dots, b_m]$. Phân số nào nhỏ hơn?
??? hint "Lời giải"
    Tạm giả sử $A$ và $B$ vô tỷ và biểu diễn liên phân số của chúng mô tả một đường đi xuống vô hạn trong cây Stern-Brocot.

    Như đã nói, trong biểu diễn này $a_0$ là số lần rẽ phải khi đi xuống, $a_1$ là số lần rẽ trái tiếp theo, và cứ thế. Vì vậy, khi so sánh $a_k$ và $b_k$, nếu $a_k = b_k$ ta chỉ việc chuyển sang so sánh $a_{k+1}$ và $b_{k+1}$. Ngược lại, nếu đang ở đoạn rẽ phải, ta kiểm tra $a_k < b_k$, còn nếu đang ở đoạn rẽ trái, ta kiểm tra $a_k > b_k$ để biết có phải $A < B$ hay không.

    Nói cách khác, với $A$ và $B$ vô tỷ, $A < B$ khi và chỉ khi $(a_0, -a_1, a_2, -a_3, \dots) < (b_0, -b_1, b_2, -b_3, \dots)$ theo so sánh từ điển.

    Bây giờ, nếu dùng $\infty$ một cách hình thức như một phần tử của biểu diễn liên phân số, ta có thể mô phỏng các số vô tỷ $A-\varepsilon$ và $A+\varepsilon$, tức là các phần tử nhỏ hơn (lớn hơn) $A$ nhưng lớn hơn (nhỏ hơn) mọi số thực khác. Cụ thể, với $A=[a_0; a_1, \dots, a_n]$, một trong hai phần tử này có thể được mô phỏng bởi $[a_0; a_1, \dots, a_n, \infty]$, phần tử còn lại bởi $[a_0; a_1, \dots, a_n - 1, 1, \infty]$.

    <!-- vi:them -->
    > **Ghi chú của người dịch:** "Lớn hơn (nhỏ hơn) mọi số thực khác" phải hiểu là trong số các số thực nhỏ hơn (lớn hơn) $A$.
    <!-- /vi:them -->

    Phần tử nào ứng với $A-\varepsilon$, phần tử nào ứng với $A+\varepsilon$ có thể xác định theo tính chẵn lẻ của $n$ hoặc bằng cách so sánh chúng như các số vô tỷ.

    === "Python"
        ```py
        # check if a < b assuming that a[-1] = b[-1] = infty and a != b
        def less(a, b):
            a = [(-1)**i*a[i] for i in range(len(a))]
            b = [(-1)**i*b[i] for i in range(len(b))]
            return a < b

        # [a0; a1, ..., ak] -> [a0, a1, ..., ak-1, 1]
        def expand(a):
            if a: # empty a = inf
                a[-1] -= 1
                a.append(1)
            return a

        # return a-eps, a+eps
        def pm_eps(a):
            b = expand(a.copy())
            a.append(float('inf'))
            b.append(float('inf'))
            return (a, b) if less(a, b) else (b, a)
        ```

!!! example "Điểm trong tốt nhất"
    Cho $\frac{0}{1} \leq \frac{p_0}{q_0} < \frac{p_1}{q_1} \leq \frac{1}{0}$. Tìm số hữu tỷ $\frac{p}{q}$ sao cho $(q; p)$ nhỏ nhất theo thứ tự từ điển và $\frac{p_0}{q_0} < \frac{p}{q} < \frac{p_1}{q_1}$.

??? hint "Lời giải"
    Theo ngôn ngữ cây Stern-Brocot, ta cần tìm tổ tiên chung gần nhất (LCA) của $\frac{p_0}{q_0}$ và $\frac{p_1}{q_1}$. Nhờ liên hệ giữa cây Stern-Brocot và liên phân số, LCA này đại khái ứng với tiền tố chung dài nhất trong biểu diễn liên phân số của $\frac{p_0}{q_0}$ và $\frac{p_1}{q_1}$.

    Vậy nếu $\frac{p_0}{q_0} = [a_0; a_1, \dots, a_{k-1}, a_k, \dots]$ và $\frac{p_1}{q_1} = [a_0; a_1, \dots, a_{k-1}, b_k, \dots]$ là các số vô tỷ thì LCA là $[a_0; a_1, \dots, \min(a_k, b_k)+1]$.

    Với $r_0$ và $r_1$ hữu tỷ, một trong hai có thể chính là LCA, khi đó ta phải xét riêng. Để lời giải cho $r_0$ và $r_1$ hữu tỷ đơn giản hơn, có thể dùng biểu diễn liên phân số của $r_0 + \varepsilon$ và $r_1 - \varepsilon$ đã suy ra ở bài trước.

    === "Python"
        ```py
        # finds lexicographically smallest (q, p)
        # such that p0/q0 < p/q < p1/q1
        def middle(p0, q0, p1, q1):
            a0 = pm_eps(fraction(p0, q0))[1]
            a1 = pm_eps(fraction(p1, q1))[0]
            a = []
            for i in range(min(len(a0), len(a1))):
                a.append(min(a0[i], a1[i]))
                if a0[i] != a1[i]:
                    break
            a[-1] += 1
            p, q = convergents(a)
            return p[-1], q[-1]
        ```

!!! example "[GCJ 2019, Round 2 - New Elements: Part 2](https://codingcompetitions.withgoogle.com/codejam/round/0000000000051679/0000000000146184)"
    Cho $N$ cặp số nguyên dương $(C_i, J_i)$. Cần tìm cặp số nguyên dương $(x, y)$ sao cho $C_i x + J_i y$ là dãy tăng nghiêm ngặt.

    Trong các cặp như vậy, tìm cặp nhỏ nhất theo thứ tự từ điển.
??? hint "Lời giải"
    Phát biểu lại: $A_i x + B_i y$ phải dương với mọi $i$, trong đó $A_i = C_i - C_{i-1}$ và $B_i = J_i - J_{i-1}$.

    Trong các bất phương trình $A_i x + B_i y > 0$ như vậy, ta có bốn nhóm đáng chú ý:

    1. $A_i, B_i > 0$: có thể bỏ qua vì ta tìm $x, y > 0$.
    2. $A_i, B_i \leq 0$: đáp án là "IMPOSSIBLE".
    3. $A_i > 0$, $B_i \leq 0$. Các ràng buộc này tương đương với $\frac{y}{x} < \frac{A_i}{-B_i}$.
    4. $A_i \leq 0$, $B_i > 0$. Các ràng buộc này tương đương với $\frac{y}{x} > \frac{-A_i}{B_i}$.

    Gọi $\frac{p_0}{q_0}$ là giá trị $\frac{-A_i}{B_i}$ lớn nhất trong nhóm thứ tư và $\frac{p_1}{q_1}$ là giá trị $\frac{A_i}{-B_i}$ nhỏ nhất trong nhóm thứ ba.

    <!-- vi:them -->
    > **Ghi chú của người dịch:** Trong mã Python bên dưới, hàm `solve()` thụt lề sai nên chạy sẽ báo IndentationError (lỗi có sẵn trong bản gốc).
    <!-- /vi:them -->

    Bài toán trở thành: cho $\frac{p_0}{q_0} < \frac{p_1}{q_1}$, tìm phân số $\frac{p}{q}$ sao cho $(q;p)$ nhỏ nhất theo thứ tự từ điển và $\frac{p_0}{q_0} < \frac{p}{q} < \frac{p_1}{q_1}$.
    === "Python"
        ```py
            def solve():
            n = int(input())
            C = [0] * n
            J = [0] * n
            # p0/q0 < y/x < p1/q1
            p0, q0 = 0, 1
            p1, q1 = 1, 0
            fail = False
            for i in range(n):
                C[i], J[i] = map(int, input().split())
                if i > 0:
                    A = C[i] - C[i-1]
                    B = J[i] - J[i-1]
                    if A <= 0 and B <= 0:
                        fail = True
                    elif B > 0 and A < 0: # y/x > (-A)/B if B > 0
                        if (-A)*q0 > p0*B:
                            p0, q0 = -A, B
                    elif B < 0 and A > 0: # y/x < A/(-B) if B < 0
                        if A*q1 < p1*(-B):
                            p1, q1 = A, -B
            if p0*q1 >= p1*q0 or fail:
                return 'IMPOSSIBLE'

            p, q = middle(p0, q0, p1, q1)
            return str(q) + ' ' + str(p)
        ```

### Cây Calkin-Wilf { #calkin-wilf-tree }

Một cách đơn giản hơn để tổ chức các liên phân số thành cây nhị phân là [cây Calkin-Wilf](https://en.wikipedia.org/wiki/Calkin–Wilf_tree).

Cây có dạng như sau:

<figure>
<img src="https://upload.wikimedia.org/wikipedia/commons/8/82/Calkin–Wilf_tree.svg" width="500px"/>
<figcaption><a href="https://commons.wikimedia.org/wiki/File:Calkin–Wilf_tree.svg">Hình ảnh</a> của <a href="https://commons.wikimedia.org/wiki/User:Olli_Niemitalo">Olli Niemitalo</a>, <a href="https://commons.wikimedia.org/wiki/User:Proz">Proz</a> được cấp phép theo <a href="https://creativecommons.org/publicdomain/zero/1.0/deed.en">CC0 1.0</a></figcaption>
</figure>

Gốc cây chứa số $\frac{1}{1}$. Đỉnh mang số $\frac{p}{q}$ có hai con là $\frac{p}{p+q}$ và $\frac{p+q}{q}$.

Khác với cây Stern-Brocot, cây Calkin-Wilf không phải là cây _tìm kiếm_ nhị phân, nên không thể dùng nó để tìm kiếm nhị phân trên số hữu tỷ.

Trong cây Calkin-Wilf, cha trực tiếp của phân số $\frac{p}{q}$ là $\frac{p-q}{q}$ khi $p>q$ và $\frac{p}{q-p}$ trong trường hợp còn lại.

Với cây Stern-Brocot, ta đã dùng công thức truy hồi của các giản phân. Để liên hệ liên phân số với cây Calkin-Wilf, ta cần nhớ lại công thức truy hồi của các thương đầy đủ. Nếu $s_k = \frac{p}{q}$ thì $s_{k+1} = \frac{q}{p \mod q} = \frac{q}{p-\lfloor p/q \rfloor \cdot q}$.

Mặt khác, nếu từ $s_k = \frac{p}{q}$ ta liên tục đi lên cha trong cây Calkin-Wilf chừng nào $p > q$, ta sẽ đến $\frac{p \mod q}{q} = \frac{1}{s_{k+1}}$. Tiếp tục như vậy, ta sẽ đến $s_{k+2}$, rồi $\frac{1}{s_{k+3}}$, và cứ thế. Từ đó suy ra:

1. Khi $a_0> 0$, cha trực tiếp của $[a_0; a_1, \dots, a_k]$ trong cây Calkin-Wilf là $\frac{p-q}{q}=[a_0 - 1; a_1, \dots, a_k]$.
2. Khi $a_0 = 0$ và $a_1 > 1$, cha trực tiếp là $\frac{p}{q-p} = [0; a_1 - 1, a_2, \dots, a_k]$.
3. Còn khi $a_0 = 0$ và $a_1 = 1$, cha trực tiếp là $\frac{p}{q-p} = [a_2; a_3, \dots, a_k]$.

Tương ứng, các con của $\frac{p}{q} = [a_0; a_1, \dots, a_k]$ là

1. $\frac{p+q}{q}=1+\frac{p}{q}$, tức là $[a_0+1; a_1, \dots, a_k]$,
2. $\frac{p}{p+q} = \frac{1}{1+\frac{q}{p}}$, tức là $[0, 1, a_0, a_1, \dots, a_k]$ khi $a_0 > 0$ và $[0, a_1+1, a_2, \dots, a_k]$ khi $a_0=0$.

Đáng chú ý, nếu đánh số các đỉnh của cây Calkin-Wilf theo thứ tự tìm kiếm theo chiều rộng (tức là gốc mang số $1$, hai con của đỉnh $v$ lần lượt mang số $2v$ và $2v+1$), thì chỉ số của một số hữu tỷ trong cây Calkin-Wilf giống với chỉ số của nó trong cây Stern-Brocot.

Do đó, các số trên cùng một mức của cây Stern-Brocot và cây Calkin-Wilf là như nhau, nhưng thứ tự của chúng khác nhau theo [hoán vị đảo bit](https://en.wikipedia.org/wiki/Bit-reversal_permutation).
## Sự hội tụ { #convergence }

Với số $r$ và giản phân thứ $k$ của nó $r_k=\frac{p_k}{q_k}$, ta có công thức sau:

$$r_k = a_0 + \sum\limits_{i=1}^k \frac{(-1)^{i-1}}{q_i q_{i-1}}.$$

Đặc biệt, điều đó nghĩa là

$$r_k - r_{k-1} = \frac{(-1)^{k-1}}{q_k q_{k-1}}$$

và

$$p_k q_{k-1} - p_{k-1} q_k = (-1)^{k-1}.$$

Từ đó suy ra

$$\left| r-\frac{p_k}{q_k} \right| \leq \frac{1}{q_{k+1}q_k} \leq \frac{1}{q_k^2}.$$

Bất đẳng thức sau đúng vì $r_k$ và $r_{k+1}$ nói chung nằm ở hai phía khác nhau của $r$, do đó

$$|r-r_k| = |r_k-r_{k+1}|-|r-r_{k+1}| \leq |r_k - r_{k+1}|.$$

??? tip "Giải thích chi tiết"

    Để đánh giá $|r-r_k|$, trước hết ta đánh giá hiệu của hai giản phân liên tiếp. Theo định nghĩa,

    $$\frac{p_k}{q_k} - \frac{p_{k-1}}{q_{k-1}} = \frac{p_k q_{k-1} - p_{k-1} q_k}{q_k q_{k-1}}.$$

    Thay $p_k$ và $q_k$ ở tử số bằng công thức truy hồi, ta được

    $$\begin{align} p_k q_{k-1} - p_{k-1} q_k &= (a_k p_{k-1} + p_{k-2}) q_{k-1} - p_{k-1} (a_k q_{k-1} + q_{k-2})
    \\&= p_{k-2} q_{k-1} - p_{k-1} q_{k-2},\end{align}$$

    vậy tử số của $r_k - r_{k-1}$ luôn bằng số đối của tử số của $r_{k-1} - r_{k-2}$. Tử số này lại bằng $1$ đối với

    $$r_1 - r_0=\left(a_0+\frac{1}{a_1}\right)-a_0=\frac{1}{a_1},$$

    do đó

    $$r_k - r_{k-1} = \frac{(-1)^{k-1}}{q_k q_{k-1}}.$$

    Điều này cho một cách biểu diễn khác của $r_k$ dưới dạng tổng riêng của một chuỗi vô hạn:

    $$r_k = (r_k - r_{k-1}) + \dots + (r_1 - r_0) + r_0
    = a_0 + \sum\limits_{i=1}^k \frac{(-1)^{i-1}}{q_i q_{i-1}}.$$

    Từ hệ thức truy hồi suy ra $q_k$ tăng đơn điệu ít nhất nhanh như dãy Fibonacci, do đó

    $$r = \lim\limits_{k \to \infty} r_k = a_0 + \sum\limits_{i=1}^\infty \frac{(-1)^{i-1}}{q_i q_{i-1}}$$

    luôn xác định, vì chuỗi này luôn hội tụ. Đáng chú ý, chuỗi phần dư

    $$r-r_k = \sum\limits_{i=k+1}^\infty \frac{(-1)^{i-1}}{q_i q_{i-1}}$$

    có cùng dấu với $(-1)^k$ do tốc độ giảm của $q_i q_{i-1}$. Vì vậy, các $r_k$ chỉ số chẵn tiến đến $r$ từ phía dưới, còn các $r_k$ chỉ số lẻ tiến đến từ phía trên:

    <!-- vi:them -->
    > **Ghi chú của người dịch:** Chính xác hơn, $q_i q_{i-1}$ tăng; đại lượng giảm là $\frac{1}{q_i q_{i-1}}$.
    <!-- /vi:them -->

    <figure><img src="https://upload.wikimedia.org/wikipedia/commons/b/b4/Golden_ration_convergents.svg" width="600px"/>
    <figcaption>_Các giản phân của $r=\phi = \frac{1+\sqrt{5}}{2}=[1;1,1,\dots]$ và khoảng cách của chúng đến $r$._</figcaption></figure>

    Từ hình này ta thấy

    $$|r-r_k| = |r_k - r_{k+1}| - |r-r_{k+1}| \leq |r_k - r_{k+1}|,$$

    vậy khoảng cách giữa $r$ và $r_k$ không bao giờ lớn hơn khoảng cách giữa $r_k$ và $r_{k+1}$:

    $$\left|r-\frac{p_k}{q_k}\right| \leq \frac{1}{q_k q_{k+1}} \leq \frac{1}{q_k^2}.$$

!!! example "Euclid mở rộng?"
    Cho $A, B, C \in \mathbb Z$. Tìm $x, y \in \mathbb Z$ sao cho $Ax + By = C$.
??? hint "Lời giải"
    Bài này thường được giải bằng [thuật toán Euclid mở rộng](../algebra/extended-euclid-algorithm.md), nhưng cũng có một lời giải đơn giản, trực tiếp bằng liên phân số.

    Gọi $\frac{A}{B}=[a_0; a_1, \dots, a_k]$. Ở trên đã chứng minh $p_k q_{k-1} - p_{k-1} q_k = (-1)^{k-1}$. Thay $p_k$ và $q_k$ bằng $A$ và $B$, ta được

    $$Aq_{k-1} - Bp_{k-1} = (-1)^{k-1} g,$$

    trong đó $g = \gcd(A, B)$. Nếu $C$ chia hết cho $g$ thì nghiệm là $x = (-1)^{k-1}\frac{C}{g} q_{k-1}$ và $y = (-1)^{k}\frac{C}{g} p_{k-1}$.
    
    === "Python"
        ```py
        # return (x, y) such that Ax+By=C
        # assumes that such (x, y) exists
        def dio(A, B, C):
            p, q = convergents(fraction(A, B))
            C //= A // p[-1] # divide by gcd(A, B)
            t = (-1) if len(p) % 2 else 1
            return t*C*q[-2], -t*C*p[-2]
        ```

## Phép biến đổi phân tuyến tính { #linear-fractional-transformations }

Một khái niệm quan trọng khác đối với liên phân số là [phép biến đổi phân tuyến tính](https://en.wikipedia.org/wiki/Linear_fractional_transformation).

!!! info "Định nghĩa"
    **Phép biến đổi phân tuyến tính** là một hàm $f : \mathbb R \to \mathbb R$ sao cho $f(x) = \frac{ax+b}{cx+d}$ với $a,b,c,d \in \mathbb R$ nào đó.

Hợp $(L_0 \circ L_1)(x) = L_0(L_1(x))$ của hai phép biến đổi phân tuyến tính $L_0(x)=\frac{a_0 x + b_0}{c_0 x + d_0}$ và $L_1(x)=\frac{a_1 x + b_1}{c_1 x + d_1}$ cũng là một phép biến đổi phân tuyến tính:

$$\frac{a_0\frac{a_1 x + b_1}{c_1 x + d_1} + b_0}{c_0 \frac{a_1 x + b_1}{c_1 x + d_1} + d_0} = \frac{a_0(a_1 x + b_1) + b_0 (c_1 x + d_1)}{c_0 (a_1 x + b_1) + d_0 (c_1 x + d_1)} = \frac{(a_0 a_1 + b_0 c_1) x + (a_0 b_1 + b_0 d_1)}{(c_0 a_1 + d_0 c_1) x + (c_0 b_1 + d_0 d_1)}.$$

Nghịch đảo của một phép biến đổi phân tuyến tính cũng là một phép biến đổi phân tuyến tính:

$$y = \frac{ax+b}{cx+d} \iff y(cx+d) = ax + b \iff x = -\frac{dy-b}{cy-a}.$$
!!! example "[DMOPC '19 Contest 7 P4 - Bob and Continued Fractions](https://dmoj.ca/problem/dmopc19c7p4)"
    Cho mảng số nguyên dương $a_1, \dots, a_n$. Cần trả lời $m$ truy vấn. Mỗi truy vấn yêu cầu tính $[a_l; a_{l+1}, \dots, a_r]$.
??? hint "Lời giải"
    Ta có thể giải bài này bằng cây phân đoạn nếu biết cách ghép nối các liên phân số.

    Nói chung, $[a_0; a_1, \dots, a_k, b_0, b_1, \dots, b_k] = [a_0; a_1, \dots, a_k, [b_1; b_2, \dots, b_k]]$.

    <!-- vi:them -->
    > **Ghi chú của người dịch:** Vế phải đúng ra là $[a_0; a_1, \dots, a_k, [b_0; b_1, \dots, b_k]]$.
    <!-- /vi:them -->

    Đặt $L_{k}(x) = [a_k; x] = a_k + \frac{1}{x} = \frac{a_k\cdot x+1}{1\cdot x + 0}$. Chú ý rằng $L_k(\infty) = a_k$. Với ký hiệu này, ta có

    $$[a_0; a_1, \dots, a_k, x] = [a_0; [a_1; [\dots; [a_k; x]]]] = (L_0 \circ L_1 \circ \dots \circ L_k)(x) = \frac{p_k x + p_{k-1}}{q_k x + q_{k-1}}.$$

    Như vậy, bài toán quy về việc tính

    $$(L_l \circ L_{l+1} \circ \dots \circ L_r)(\infty).$$

    Phép hợp các biến đổi có tính kết hợp, nên ta có thể tính ở mỗi nút của cây phân đoạn hợp của các biến đổi trong cây con của nó.

!!! example "Phép biến đổi phân tuyến tính của một liên phân số"
    Cho $L(x) = \frac{ax+b}{cx+d}$. Tính biểu diễn liên phân số $[b_0; b_1, \dots, b_m]$ của $L(A)$ với $A=[a_0; a_1, \dots, a_n]$.

    _Nhờ đó ta tính được $A + \frac{p}{q} = \frac{qA + p}{q}$ và $A \cdot \frac{p}{q} = \frac{p A}{q}$ với mọi $\frac{p}{q}$._

??? hint "Lời giải"
    Như đã nhận xét ở trên, $[a_0; a_1, \dots, a_k] = (L_{a_0} \circ L_{a_1} \circ \dots \circ L_{a_k})(\infty)$, do đó $L([a_0; a_1, \dots, a_k]) = (L \circ L_{a_0} \circ L_{a_1} \circ \dots L_{a_k})(\infty)$.

    Vì vậy, bằng cách lần lượt thêm $L_{a_0}$, $L_{a_1}$, và cứ thế, ta tính được

    $$(L \circ L_{a_0} \circ \dots \circ L_{a_k})(x) = L\left(\frac{p_k x + p_{k-1}}{q_k x + q_{k-1}}\right)=\frac{a_k x + b_k}{c_k x + d_k}.$$

    Vì $L(x)$ khả nghịch nên nó cũng đơn điệu theo $x$. Do đó, với mọi $x \geq 0$, giá trị $L(\frac{p_k x + p_{k-1}}{q_k x + q_{k-1}})$ nằm giữa $L(\frac{p_k}{q_k}) = \frac{a_k}{c_k}$ và $L(\frac{p_{k-1}}{q_{k-1}}) = \frac{b_k}{d_k}$.

    <!-- vi:them -->
    > **Ghi chú của người dịch:** Phép biến đổi phân tuyến tính chỉ đơn điệu trên từng khoảng không chứa cực của nó. Kết luận "nằm giữa" cần $c_k$ và $d_k$ cùng dấu.
    <!-- /vi:them -->

    Hơn nữa, với $x=[a_{k+1}; \dots, a_n]$ giá trị này đúng bằng $L(A)$. Do đó $b_0 = \lfloor L(A) \rfloor$ nằm giữa $\lfloor L(\frac{p_k}{q_k}) \rfloor$ và $\lfloor L(\frac{p_{k-1}}{q_{k-1}}) \rfloor$. Khi hai giá trị này bằng nhau, chúng cũng bằng $b_0$.

    Chú ý rằng $L(A) = (L_{b_0} \circ L_{b_1} \circ \dots \circ L_{b_m})(\infty)$. Khi đã biết $b_0$, ta hợp $L_{b_0}^{-1}$ vào biến đổi hiện tại rồi tiếp tục thêm $L_{a_{k+1}}$, $L_{a_{k+2}}$, và cứ thế, chờ đến khi các phần nguyên mới trùng nhau để suy ra $b_1$, rồi tiếp tục cho đến khi khôi phục được toàn bộ $[b_0; b_1, \dots, b_m]$.

!!! example "Số học trên liên phân số"
    Cho $A=[a_0; a_1, \dots, a_n]$ và $B=[b_0; b_1, \dots, b_m]$. Tính biểu diễn liên phân số của $A+B$ và $A \cdot B$.
??? hint "Lời giải"
    Ý tưởng tương tự bài trước, nhưng thay vì $L(x) = \frac{ax+b}{cx+d}$, ta xét phép biến đổi phân tuyến tính hai biến $L(x, y) = \frac{axy+bx+cy+d}{exy+fx+gy+h}$.

    Thay vì $L(x) \mapsto L(L_{a_k}(x))$, ta cập nhật biến đổi hiện tại theo $L(x, y) \mapsto L(L_{a_k}(x), y)$ hoặc $L(x, y) \mapsto L(x, L_{b_k}(y))$.

    Sau đó kiểm tra xem $\lfloor \frac{a}{e} \rfloor = \lfloor \frac{b}{f} \rfloor = \lfloor \frac{c}{g} \rfloor = \lfloor \frac{d}{h} \rfloor$ hay không; nếu tất cả bằng nhau thì lấy giá trị này làm $c_k$ của liên phân số kết quả và cập nhật biến đổi theo

    $$L(x, y) \mapsto \frac{1}{L(x, y) - c_k}.$$

!!! info "Định nghĩa"
    Liên phân số $x = [a_0; a_1, \dots]$ được gọi là **tuần hoàn** nếu $x = [a_0; a_1, \dots, a_k, x]$ với $k$ nào đó.

    Liên phân số $x = [a_0; a_1, \dots]$ được gọi là **tuần hoàn từ một vị trí nào đó** (eventually periodic) nếu $x = [a_0; a_1, \dots, a_k, y]$, trong đó $y$ tuần hoàn.

Với $x = [1; 1, 1, \dots]$ ta có $x = 1 + \frac{1}{x}$, do đó $x^2 = x + 1$. Giữa liên phân số tuần hoàn và phương trình bậc hai có một mối liên hệ tổng quát. Xét phương trình sau:

$$ x = [a_0; a_1, \dots, a_k, x].$$

Một mặt, phương trình này nghĩa là biểu diễn liên phân số của $x$ tuần hoàn với chu kỳ $k+1$.

Mặt khác, theo công thức giản phân, phương trình này nghĩa là

$$x = \frac{p_k x + p_{k-1}}{q_k x + q_{k-1}}.$$

Tức là $x$ là ảnh của chính nó qua một phép biến đổi phân tuyến tính. Từ phương trình này suy ra $x$ là nghiệm của phương trình bậc hai:

$$q_k x^2 + (q_{k-1}-p_k)x - p_{k-1} = 0.$$

Lập luận tương tự áp dụng cho liên phân số tuần hoàn từ một vị trí, tức là $x = [a_0; a_1, \dots, a_k, y]$ với $y=[b_0; b_1, \dots, b_k, y]$. Thật vậy, từ đẳng thức thứ nhất ta có $x = L_0(y)$, từ đẳng thức thứ hai ta có $y = L_1(y)$, trong đó $L_0$ và $L_1$ là các phép biến đổi phân tuyến tính. Do đó,

$$x = (L_0 \circ L_1)(y) = (L_0 \circ L_1 \circ L_0^{-1})(x).$$

Có thể chứng minh thêm (Lagrange là người đầu tiên làm điều này) rằng với mọi phương trình bậc hai $ax^2+bx+c=0$ hệ số nguyên, nghiệm $x$ của nó là một liên phân số tuần hoàn từ một vị trí nào đó.

<!-- vi:them -->
> **Ghi chú của người dịch:** Cần thêm điều kiện nghiệm là số vô tỷ; nghiệm hữu tỷ cho liên phân số hữu hạn.
<!-- /vi:them -->

!!! example "Số vô tỷ bậc hai"
    Tìm liên phân số của $\alpha = \frac{x+y\sqrt{n}}{z}$, trong đó $x, y, z, n \in \mathbb Z$ và $n > 0$ không là số chính phương.
??? hint "Lời giải"
    Với thương đầy đủ thứ $k$ của số này, $s_k$, nói chung ta có

    $$\alpha = [a_0; a_1, \dots, a_{k-1}, s_k] = \frac{s_k p_{k-1} + p_{k-2}}{s_k q_{k-1} + q_{k-2}}.$$

    Do đó,

    $$s_k = -\frac{\alpha q_{k-1} - p_{k-1}}{\alpha q_k - p_k} = -\frac{q_{k-1} y \sqrt n + (x q_{k-1} - z p_{k-1})}{q_k y \sqrt n + (xq_k-zp_k)}.$$

    Nhân cả tử và mẫu với $(xq_k - zp_k) - q_k y \sqrt n$, ta khử được $\sqrt n$ ở mẫu, vậy các thương đầy đủ có dạng

    <!-- vi:them -->
    > **Ghi chú của người dịch:** Công thức của $s_k$ ngay trên thực ra cho $s_{k+1}$; để được $s_k$ phải thay các chỉ số $k, k-1$ bằng $k-1, k-2$.
    <!-- /vi:them -->

    $$s_k = \frac{x_k + y_k \sqrt n}{z_k}.$$

    Ta tìm $s_{k+1}$ khi đã biết $s_k$.

    Trước hết, $a_k = \lfloor s_k \rfloor = \left\lfloor \frac{x_k + y_k \lfloor \sqrt n \rfloor}{z_k} \right\rfloor$. Khi đó,

    <!-- vi:them -->
    > **Ghi chú của người dịch:** Công thức phần nguyên này đúng khi $y_k = \pm 1$ và cùng dấu với $z_k$ (như trường hợp $\sqrt n$). Với $|y_k|>1$ thì không đúng nữa, ví dụ $\lfloor 3\sqrt 2 \rfloor = 4$ nhưng $3\lfloor\sqrt 2\rfloor = 3$.
    <!-- /vi:them -->

    $$s_{k+1} = \frac{1}{s_k-a_k} = \frac{z_k}{(x_k - z_k a_k) + y_k \sqrt n} = \frac{z_k (x_k - y_k a_k) - y_k z_k \sqrt n}{(x_k - y_k a_k)^2 - y_k^2 n}.$$

    Như vậy, nếu đặt $t_k = x_k - y_k a_k$ thì

    <!-- vi:them -->
    > **Ghi chú của người dịch:** Đúng ra $t_k = x_k - z_k a_k$ (kể cả ở hai phân thức phía trên), khớp với mẫu số $(x_k - z_k a_k) + y_k \sqrt n$ và với mã bên dưới.
    <!-- /vi:them -->

    \begin{align}x_{k+1} &=& z_k t_k, \\ y_{k+1} &=& -y_k z_k, \\ z_{k+1} &=& t_k^2 - y_k^2 n.\end{align}

    Điểm hay của cách biểu diễn này là nếu rút gọn $x_{k+1}, y_{k+1}, z_{k+1}$ cho ước chung lớn nhất của chúng thì kết quả là duy nhất. Nhờ đó ta kiểm tra được trạng thái hiện tại đã xuất hiện hay chưa, và xuất hiện lần trước ở chỉ số nào.

    Dưới đây là mã tính biểu diễn liên phân số của $\alpha = \sqrt n$:

    === "Python"
        ```py
        # compute the continued fraction of sqrt(n)
        def sqrt(n):
            n0 = math.floor(math.sqrt(n))
            x, y, z = 1, 0, 1
            a = []
            def step(x, y, z):
                a.append((x * n0 + y) // z)
                t = y - a[-1]*z
                x, y, z = -z*x, z*t, t**2 - n*x**2
                g = math.gcd(x, math.gcd(y, z))
                return x // g, y // g, z // g

            used = dict()
            for i in range(n):
                used[x, y, z] = i
                x, y, z = step(x, y, z)
                if (x, y, z) in used:
                    return a
        ```

    Dùng cùng hàm `step` nhưng với $x$, $y$, $z$ ban đầu khác, ta tính được cho $\frac{x+y \sqrt{n}}{z}$ bất kỳ.

    <!-- vi:them -->
    > **Ghi chú của người dịch:** Vì `step` thay $\sqrt n$ bằng $\lfloor\sqrt n\rfloor$ khi lấy phần nguyên, cần đưa số ban đầu về dạng có hệ số của căn bằng $1$, ví dụ viết $3\sqrt 2$ thành $\sqrt{18}$.
    <!-- /vi:them -->

!!! example "[Tavrida NU Akai Contest - Continued Fraction](https://timus.online/problem.aspx?space=1&num=1814)"
    Cho $x$ và $k$, $x$ không là số chính phương. Đặt $\sqrt x = [a_0; a_1, \dots]$, tìm $\frac{p_k}{q_k}=[a_0; a_1, \dots, a_k]$ với $0 \leq k \leq 10^9$.
??? hint "Lời giải"
    Sau khi tính chu kỳ của $\sqrt x$, ta có thể tính $a_k$ bằng lũy thừa nhị phân trên phép biến đổi phân tuyến tính sinh bởi biểu diễn liên phân số. Để tìm biến đổi kết quả, ta gộp chu kỳ độ dài $T$ thành một biến đổi duy nhất, lặp nó $\lfloor \frac{k-1}{T}\rfloor$ lần, rồi ghép thủ công với các biến đổi còn lại.

    <!-- vi:them -->
    > **Ghi chú của người dịch:** Đại lượng cần tính bằng cách này là $\frac{p_k}{q_k}$, không phải $a_k$.
    <!-- /vi:them -->

    === "Python"
        ```py
        x, k = map(int, input().split())

        mod = 10**9+7
        
        # compose (A[0]*x + A[1]) / (A[2]*x + A[3]) and (B[0]*x + B[1]) / (B[2]*x + B[3])
        def combine(A, B):
            return [t % mod for t in [A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3], A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3]]]

        A = [1, 0, 0, 1] # (x + 0) / (0*x + 1) = x

        a = sqrt(x)

        T = len(a) - 1 # period of a

        # apply ak + 1/x = (ak*x+1)/(1x+0) to (Ax + B) / (Cx + D)
        for i in reversed(range(1, len(a))):
            A = combine([a[i], 1, 1, 0], A)

        def bpow(A, n):
            return [1, 0, 0, 1] if not n else combine(A, bpow(A, n-1)) if n % 2 else bpow(combine(A, A), n // 2)


        C = (0, 1, 0, 0) # = 1 / 0
        while k % T:
            i = k % T
            C = combine([a[i], 1, 1, 0], C)
            k -= 1

        C = combine(bpow(A, k // T), C)
        C = combine([a[0], 1, 1, 0], C)
        print(str(C[1]) + '/' + str(C[3]))
        ```

## Diễn giải hình học { #geometric-interpretation }

Đặt $\vec r_k = (q_k;p_k)$ ứng với giản phân $r_k = \frac{p_k}{q_k}$. Khi đó ta có công thức truy hồi:

$$\vec r_k = a_k \vec r_{k-1} + \vec r_{k-2}.$$

Đặt $\vec r = (1;r)$. Khi đó mỗi vectơ $(x;y)$ ứng với số bằng hệ số góc $\frac{y}{x}$ của nó.

Với khái niệm [tích giả vô hướng](../geometry/basic-geometry.md) $(x_1;y_1) \times (x_2;y_2) = x_1 y_2 - x_2 y_1$, có thể chứng minh (xem giải thích bên dưới) rằng

$$s_k = -\frac{\vec r_{k-2} \times \vec r}{\vec r_{k-1} \times \vec r} = \left|\frac{\vec r_{k-2} \times \vec r}{\vec r_{k-1} \times \vec r}\right|.$$

Đẳng thức cuối đúng vì $r_{k-1}$ và $r_{k-2}$ nằm ở hai phía khác nhau của $r$, nên tích giả vô hướng của $\vec r_{k-1}$ và của $\vec r_{k-2}$ với $\vec r$ trái dấu nhau. Vì $a_k = \lfloor s_k \rfloor$, công thức của $\vec r_k$ trở thành

$$\vec r_k = \vec r_{k-2} + \left\lfloor \left| \frac{\vec r \times \vec r_{k-2}}{\vec r \times \vec r_{k-1}}\right|\right\rfloor \vec r_{k-1}.$$

Lưu ý rằng $\vec r_k \times r = (q;p) \times (1;r) = qr - p$, do đó

$$a_k = \left\lfloor \left| \frac{q_{k-1}r-p_{k-1}}{q_{k-2}r-p_{k-2}} \right| \right\rfloor.$$

??? hint "Giải thích"
    Như đã nói, $a_k = \lfloor s_k \rfloor$, trong đó $s_k = [a_k; a_{k+1}, a_{k+2}, \dots]$. Mặt khác, từ công thức truy hồi của giản phân ta có

    $$r = [a_0; a_1, \dots, a_{k-1}, s_k] = \frac{s_k p_{k-1} + p_{k-2}}{s_k q_{k-1} + q_{k-2}}.$$

    Viết dưới dạng vectơ:

    $$\vec r \parallel s_k \vec r_{k-1} + \vec r_{k-2},$$

    nghĩa là $\vec r$ và $s_k \vec r_{k-1} + \vec r_{k-2}$ cùng phương (tức là có cùng hệ số góc). Lấy [tích giả vô hướng](../geometry/basic-geometry.md) của hai vế với $\vec r$, ta được

    $$0 = s_k (\vec r_{k-1} \times \vec r) + (\vec r_{k-2} \times \vec r),$$

    từ đó có công thức cuối cùng

    $$s_k = -\frac{\vec r_{k-2} \times \vec r}{\vec r_{k-1} \times \vec r}.$$

!!! example "Thuật toán kéo mũi"
    Mỗi lần cộng $\vec r_{k-1}$ vào vectơ $\vec p$, giá trị $\vec p \times \vec r$ tăng thêm $\vec r_{k-1} \times \vec r$.

    Như vậy, $a_k=\lfloor s_k \rfloor$ là số nguyên lớn nhất các vectơ $\vec r_{k-1}$ có thể cộng vào $\vec r_{k-2}$ mà không làm đổi dấu tích có hướng với $\vec r$.

    Nói cách khác, $a_k$ là số lần tối đa có thể cộng $\vec r_{k-1}$ vào $\vec r_{k-2}$ mà không vượt qua đường thẳng xác định bởi $\vec r$:

    <figure><img src="https://upload.wikimedia.org/wikipedia/commons/9/92/Continued_convergents_geometry.svg" width="700px"/>
    <figcaption>_Các giản phân của $r=\frac{7}{9}=[0;1,3,2]$. Các giản phân trung gian ứng với những điểm nằm giữa các mũi tên xám._</figcaption></figure>

    Trong hình trên, $\vec r_2 = (4;3)$ thu được bằng cách cộng lặp lại $\vec r_1 = (1;1)$ vào $\vec r_0 = (1;0)$.

    Khi không thể cộng thêm $\vec r_1$ vào $\vec r_0$ mà không vượt qua đường thẳng $y=rx$, ta chuyển sang phía bên kia và cộng lặp lại $\vec r_2$ vào $\vec r_1$ để được $\vec r_3 = (9;7)$.

    Quá trình này sinh ra các vectơ dài dần theo cấp số mũ và tiến sát đường thẳng.

    Vì tính chất này, Boris Delaunay gọi quá trình sinh các vectơ giản phân liên tiếp là **thuật toán kéo mũi** (nose stretching algorithm).

Xét tam giác với ba đỉnh $\vec r_{k-2}$, $\vec r_{k}$ và $\vec 0$, ta thấy hai lần diện tích của nó là

$$|\vec r_{k-2} \times \vec r_k| = |\vec r_{k-2} \times (\vec r_{k-2} + a_k \vec r_{k-1})| = a_k |\vec r_{k-2} \times \vec r_{k-1}| = a_k.$$

Kết hợp với [định lý Pick](../geometry/picks-theorem.md), điều này nghĩa là không có điểm nguyên nào nằm hẳn bên trong tam giác, và các điểm nguyên duy nhất trên biên là $\vec 0$ và $\vec r_{k-2} + t \cdot \vec r_{k-1}$ với mọi số nguyên $t$ sao cho $0 \leq t \leq a_k$. Gộp lại trên mọi $k$, suy ra không có điểm nguyên nào nằm trong miền giữa đa giác tạo bởi các vectơ giản phân chỉ số chẵn và đa giác tạo bởi các vectơ chỉ số lẻ.

Từ đó lại suy ra các $\vec r_k$ chỉ số lẻ tạo thành bao lồi của các điểm nguyên có $x \geq 0$ nằm phía trên đường thẳng $y=rx$, còn các $\vec r_k$ chỉ số chẵn tạo thành bao lồi của các điểm nguyên có $x > 0$ nằm phía dưới đường thẳng $y=rx$.


!!! info "Định nghĩa"

    Các đa giác này còn được gọi là **đa giác Klein**, đặt theo tên Felix Klein, người đầu tiên đề xuất cách diễn giải hình học này cho liên phân số.

## Các ví dụ bài toán { #problem-examples }

Sau khi đã giới thiệu các tính chất và khái niệm quan trọng nhất, giờ là lúc đi vào các ví dụ bài toán cụ thể.

!!! example "Bao lồi dưới đường thẳng"
    Tìm bao lồi của các điểm nguyên $(x;y)$ sao cho $0 \leq x \leq N$ và $0 \leq y \leq rx$ với $r=[a_0;a_1,\dots,a_k]=\frac{p_k}{q_k}$.

??? hint "Lời giải"
    Nếu xét tập không bị chặn $0 \leq x$ thì bao lồi trên chính là đường thẳng $y=rx$.

    Tuy nhiên, với thêm ràng buộc $x \leq N$, đến một lúc nào đó ta phải rời khỏi đường thẳng để vẫn có bao lồi đúng.

    Đặt $t = \lfloor \frac{N}{q_k}\rfloor$, khi đó $t$ điểm nguyên đầu tiên trên bao sau $(0;0)$ là $\alpha \cdot (q_k; p_k)$ với $1 \leq \alpha \leq t$ nguyên.

    Tuy nhiên $(t+1)(q_k; p_k)$ không thể là điểm nguyên tiếp theo vì $(t+1)q_k$ lớn hơn $N$.

    Để đến các điểm nguyên tiếp theo trên bao, ta cần đến điểm $(x;y)$ lệch khỏi $y=rx$ ít nhất, đồng thời vẫn đảm bảo $x \leq N$.

    <figure><img src="https://upload.wikimedia.org/wikipedia/commons/b/b1/Lattice-hull.svg" width="500px"/>
    <figcaption>Bao lồi của các điểm nguyên dưới $y=\frac{4}{7}x$ với $0 \leq x \leq 19$ gồm các điểm $(0;0), (7;4), (14;8), (16;9), (18;10), (19;10)$.</figcaption></figure>

    Gọi $(x; y)$ là điểm cuối hiện tại của bao lồi. Khi đó điểm tiếp theo $(x'; y')$ thỏa $x' \leq N$ và $(x'; y') - (x; y) = (\Delta x; \Delta y)$ nằm gần đường thẳng $y=rx$ nhất có thể. Nói cách khác, $(\Delta x; \Delta y)$ làm cực đại $r \Delta x - \Delta y$ với điều kiện $\Delta x \leq N - x$ và $\Delta y \leq r \Delta x$.

    <!-- vi:them -->
    > **Ghi chú của người dịch:** Theo yêu cầu "gần đường thẳng nhất", đại lượng $r \Delta x - \Delta y$ phải được làm cực tiểu, không phải cực đại.
    <!-- /vi:them -->

    Các điểm như vậy nằm trên bao lồi của các điểm nguyên dưới $y=rx$. Nói cách khác, $(\Delta x; \Delta y)$ phải là một giản phân trung gian dưới của $r$.

    Như vậy, $(\Delta x; \Delta y)$ có dạng $(q_{i-1}; p_{i-1}) + t \cdot (q_i; p_i)$ với số lẻ $i$ nào đó và $0 \leq t < a_i$.

    <!-- vi:them -->
    > **Ghi chú của người dịch:** Theo quy ước chỉ số của bài, $a_i$ ở đây (và trong đẳng thức $q_{i-1} + a_i q_i = q_{i+1}$ bên dưới) đúng ra là $a_{i+1}$.
    <!-- /vi:them -->

    Để tìm $i$ như vậy, ta duyệt mọi $i$ có thể, bắt đầu từ $i$ lớn nhất, và dùng $t = \lfloor \frac{N-x-q_{i-1}}{q_i} \rfloor$ cho các $i$ thỏa $N-x-q_{i-1} \geq 0$.

    Với $(\Delta x; \Delta y) = (q_{i-1}; p_{i-1}) + t \cdot (q_i; p_i)$, điều kiện $\Delta y \leq r \Delta x$ được bảo toàn nhờ tính chất của giản phân trung gian.

    Còn $t < a_i$ đúng vì ta đã dùng hết các giản phân trung gian sinh từ $i+2$, do đó $x + q_{i-1} + a_i q_i = x+q_{i+1}$ lớn hơn $N$.

    Khi đó ta có thể cộng $(\Delta x; \Delta y)$ vào $(x;y)$ đúng $k = \lfloor \frac{N-x}{\Delta x} \rfloor$ lần trước khi vượt quá $N$, sau đó thử giản phân trung gian tiếp theo.

    === "C++"
        ```cpp
        // returns [ah, ph, qh] such that points r[i]=(ph[i], qh[i]) constitute upper convex hull
        // of lattice points on 0 <= x <= N and 0 <= y <= r * x, where r = [a0; a1, a2, ...]
        // and there are ah[i]-1 integer points on the segment between r[i] and r[i+1]
        auto hull(auto a, int N) {
            auto [p, q] = convergents(a);
            int t = N / q.back();
            vector ah = {t};
            vector ph = {0, t*p.back()};
            vector qh = {0, t*q.back()};

            for(int i = q.size() - 1; i >= 0; i--) {
                if(i % 2) {
                    while(qh.back() + q[i - 1] <= N) {
                        t = (N - qh.back() - q[i - 1]) / q[i];
                        int dp = p[i - 1] + t * p[i];
                        int dq = q[i - 1] + t * q[i];
                        int k = (N - qh.back()) / dq;
                        ah.push_back(k);
                        ph.push_back(ph.back() + k * dp);
                        qh.push_back(qh.back() + k * dq);
                    }
                }
            }
            return make_tuple(ah, ph, qh);
        }
        ```
    === "Python"
        ```py
        # returns [ah, ph, qh] such that points r[i]=(ph[i], qh[i]) constitute upper convex hull
        # of lattice points on 0 <= x <= N and 0 <= y <= r * x, where r = [a0; a1, a2, ...]
        # and there are ah[i]-1 integer points on the segment between r[i] and r[i+1]
        def hull(a, N):
            p, q = convergents(a)
            t = N // q[-1]
            ah = [t]
            ph = [0, t*p[-1]]
            qh = [0, t*q[-1]]
            for i in reversed(range(len(q))):
                if i % 2 == 1:
                    while qh[-1] + q[i-1] <= N:
                        t = (N - qh[-1] - q[i-1]) // q[i]
                        dp = p[i-1] + t*p[i]
                        dq = q[i-1] + t*q[i]
                        k = (N - qh[-1]) // dq
                        ah.append(k)
                        ph.append(ph[-1] + k * dp)
                        qh.append(qh[-1] + k * dq)
            return ah, ph, qh
        ```

!!! example "[Timus - Crime and Punishment](https://timus.online/problem.aspx?space=1&num=1430)"
    Cho các số nguyên $A$, $B$ và $N$. Tìm $x \geq 0$ và $y \geq 0$ sao cho $Ax + By \leq N$ và $Ax + By$ lớn nhất có thể.

??? hint "Lời giải"
    Trong bài này $1 \leq A, B, N \leq 2 \cdot 10^9$, nên có thể giải trong $O(\sqrt N)$. Tuy nhiên, có lời giải $O(\log N)$ bằng liên phân số.

    Cho tiện, ta đảo chiều của $x$ bằng phép thế $x \mapsto \lfloor \frac{N}{A}\rfloor - x$, khi đó cần tìm điểm $(x; y)$ sao cho $0 \leq x \leq \lfloor \frac{N}{A} \rfloor$, $By - Ax \leq N \;\bmod\; A$ và $By - Ax$ lớn nhất có thể. Giá trị $y$ tối ưu ứng với mỗi $x$ là $\lfloor \frac{Ax + (N \bmod A)}{B} \rfloor$.

    Để xử lý tổng quát hơn, ta viết hàm tìm điểm tốt nhất trên $0 \leq x \leq N$ và $y = \lfloor \frac{Ax+B}{C} \rfloor$.

    Ý tưởng cốt lõi về cơ bản lặp lại bài trước, nhưng thay vì dùng các giản phân trung gian dưới để rời xa đường thẳng, ta dùng các giản phân trung gian trên để tiến gần đường thẳng mà không cắt qua nó và không vi phạm $x \leq N$. Đáng tiếc là khác với bài trước, ta phải đảm bảo không vượt qua đường thẳng $y=\frac{Ax+B}{C}$ khi tiến gần nó, nên cần lưu ý điều này khi tính hệ số $t$ của giản phân trung gian.

    === "Python"
        ```py
        # (x, y) such that y = (A*x+B) // C,
        # Cy - Ax is max and 0 <= x <= N.
        def closest(A, B, C, N):
            # y <= (A*x + B)/C <=> diff(x, y) <= B
            def diff(x, y):
                return C*y-A*x
            a = fraction(A, C)
            p, q = convergents(a)
            ph = [B // C]
            qh = [0]
            for i in range(2, len(q) - 1):
                if i % 2 == 0:
                    while diff(qh[-1] + q[i+1], ph[-1] + p[i+1]) <= B:
                        t = 1 + (diff(qh[-1] + q[i-1], ph[-1] + p[i-1]) - B - 1) // abs(diff(q[i], p[i]))
                        dp = p[i-1] + t*p[i]
                        dq = q[i-1] + t*q[i]
                        k = (N - qh[-1]) // dq
                        if k == 0:
                            return qh[-1], ph[-1]
                        if diff(dq, dp) != 0:
                            k = min(k, (B - diff(qh[-1], ph[-1])) // diff(dq, dp))
                        qh.append(qh[-1] + k*dq)
                        ph.append(ph[-1] + k*dp)
            return qh[-1], ph[-1]

        def solve(A, B, N):
            x, y = closest(A, N % A, B, N // A)
            return N // A - x, y
        ```

!!! example "[June Challenge 2017 - Euler Sum](https://www.codechef.com/problems/ES)"
    Tính $\sum\limits_{x=1}^N \lfloor ex \rfloor$, trong đó $e = [2; 1, 2, 1, 1, 4, 1, 1, 6, 1, \dots, 1, 2n, 1, \dots]$ là số Euler và $N \leq 10^{4000}$.

??? hint "Lời giải"
    Tổng này bằng số điểm nguyên $(x;y)$ sao cho $1 \leq x \leq N$ và $1 \leq y \leq ex$.

    Sau khi dựng bao lồi của các điểm nằm dưới $y=ex$, ta tính được số này bằng [định lý Pick](../geometry/picks-theorem.md):

    === "C++"
        ```cpp
        // sum floor(k * x) for k in [1, N] and x = [a0; a1, a2, ...]
        int sum_floor(auto a, int N) {
            N++;
            auto [ah, ph, qh] = hull(a, N);

            // The number of lattice points within a vertical right trapezoid
            // on points (0; 0) - (0; y1) - (dx; y2) - (dx; 0) that has
            // a+1 integer points on the segment (0; y1) - (dx; y2).
            auto picks = [](int y1, int y2, int dx, int a) {
                int b = y1 + y2 + a + dx;
                int A = (y1 + y2) * dx;
                return (A - b + 2) / 2 + b - (y2 + 1);
            };

            int ans = 0;
            for(size_t i = 1; i < qh.size(); i++) {
                ans += picks(ph[i - 1], ph[i], qh[i] - qh[i - 1], ah[i - 1]);
            }
            return ans - N;
        }
        ```
    === "Python"
        ```py
        # sum floor(k * x) for k in [1, N] and x = [a0; a1, a2, ...]
        def sum_floor(a, N):
            N += 1
            ah, ph, qh = hull(a, N)

            # The number of lattice points within a vertical right trapezoid
            # on points (0; 0) - (0; y1) - (dx; y2) - (dx; 0) that has
            # a+1 integer points on the segment (0; y1) - (dx; y2).
            def picks(y1, y2, dx, a):
                b = y1 + y2 + a + dx
                A = (y1 + y2) * dx
                return (A - b + 2) // 2 + b - (y2 + 1)

            ans = 0
            for i in range(1, len(qh)):
                ans += picks(ph[i-1], ph[i], qh[i]-qh[i-1], ah[i-1])
            return ans - N
        ``` 

!!! example "[NAIPC 2019 - It's a Mod, Mod, Mod, Mod World](https://open.kattis.com/problems/itsamodmodmodmodworld)"
    Cho $p$, $q$ và $n$, tính $\sum\limits_{i=1}^n [p \cdot i \bmod q]$.

??? hint "Lời giải"
    Bài này quy về bài trước nếu để ý rằng $a \bmod b = a - \lfloor \frac{a}{b} \rfloor b$. Nhờ đó tổng trở thành

    $$\sum\limits_{i=1}^n \left(p \cdot i - \left\lfloor \frac{p \cdot i}{q} \right\rfloor q\right) = \frac{pn(n+1)}{2}-q\sum\limits_{i=1}^n \left\lfloor \frac{p \cdot i}{q}\right\rfloor.$$

    Mà việc tính tổng $\lfloor rx \rfloor$ với $x$ từ $1$ đến $N$ thì ta đã làm được ở bài trước.

    === "C++"
        ```cpp
        void solve(int p, int q, int N) {
            cout << p * N * (N + 1) / 2 - q * sum_floor(fraction(p, q), N) << "\n";
        }
        ```
    === "Python"
        ```py
        def solve(p, q, N):
            return p * N * (N + 1) // 2 - q * sum_floor(fraction(p, q), N)
        ``` 

!!! example "[Library Checker - Sum of Floor of Linear](https://judge.yosupo.jp/problem/sum_of_floor_of_linear)"
    Cho $N$, $M$, $A$ và $B$, tính $\sum\limits_{i=0}^{N-1} \lfloor \frac{A \cdot i + B}{M} \rfloor$.

??? hint "Lời giải"
    Đây là bài rắc rối nhất về mặt kỹ thuật cho đến giờ.

    Có thể dùng cùng cách tiếp cận và dựng toàn bộ bao lồi của các điểm nằm dưới đường thẳng $y = \frac{Ax+B}{M}$.

    Ta đã biết cách giải khi $B = 0$. Hơn nữa, ta đã biết cách dựng bao lồi này đến điểm nguyên gần đường thẳng nhất trên đoạn $[0, N-1]$ (điều này đã làm ở bài "Crime and Punishment" bên trên).

    Bây giờ chú ý rằng một khi đã đến điểm gần đường thẳng nhất, ta có thể coi đường thẳng thực ra đi qua điểm đó, vì trên $[0, N-1]$ không còn điểm nguyên nào nằm giữa đường thẳng thật và đường thẳng được hạ xuống một chút để đi qua điểm gần nhất.

    Như vậy, để dựng toàn bộ bao lồi dưới đường thẳng $y=\frac{Ax+B}{M}$ trên $[0, N-1]$, ta dựng đến điểm gần đường thẳng nhất trên $[0, N-1]$ rồi tiếp tục như thể đường thẳng đi qua điểm đó, dùng lại thuật toán dựng bao lồi với $B=0$:

    === "Python"
        ```py
        # hull of lattice (x, y) such that C*y <= A*x+B
        def hull(A, B, C, N):
            def diff(x, y):
                return C*y-A*x
            a = fraction(A, C)
            p, q = convergents(a)
            ah = []
            ph = [B // C]
            qh = [0]

            def insert(dq, dp):
                k = (N - qh[-1]) // dq
                if diff(dq, dp) > 0:
                    k = min(k, (B - diff(qh[-1], ph[-1])) // diff(dq, dp))
                ah.append(k)
                qh.append(qh[-1] + k*dq)
                ph.append(ph[-1] + k*dp)

            for i in range(1, len(q) - 1):
                if i % 2 == 0:
                    while diff(qh[-1] + q[i+1], ph[-1] + p[i+1]) <= B:
                        t = (B - diff(qh[-1] + q[i+1], ph[-1] + p[i+1])) // abs(diff(q[i], p[i]))
                        dp = p[i+1] - t*p[i]
                        dq = q[i+1] - t*q[i]
                        if dq < 0 or qh[-1] + dq > N:
                            break
                        insert(dq, dp)

            insert(q[-1], p[-1])

            for i in reversed(range(len(q))):
                if i % 2 == 1:
                    while qh[-1] + q[i-1] <= N:
                        t = (N - qh[-1] - q[i-1]) // q[i]
                        dp = p[i-1] + t*p[i]
                        dq = q[i-1] + t*q[i]
                        insert(dq, dp)
            return ah, ph, qh
        ```

!!! example "[OKC 2 - From Modular to Rational](https://codeforces.com/gym/102354/problem/I)"
    Có một số hữu tỷ $\frac{p}{q}$ với $1 \leq p, q \leq 10^9$. Bạn được hỏi giá trị của $p q^{-1}$ modulo $m \sim 10^9$ với vài số nguyên tố $m$. Hãy khôi phục $\frac{p}{q}$.

    _Phát biểu tương đương:_ Tìm $x$ làm cực tiểu $Ax \;\bmod\; M$ với $1 \leq x \leq N$.

??? hint "Lời giải"
    Theo định lý thặng dư Trung Hoa, hỏi kết quả modulo vài số nguyên tố cũng như hỏi modulo tích của chúng. Vì vậy, không mất tính tổng quát, ta giả sử đã biết số dư modulo một số $m$ đủ lớn.

    Với số dư $r$ cho trước, phương trình $p \equiv qr \pmod m$ có thể có nhiều nghiệm $(p, q)$. Tuy nhiên, nếu $(p_1, q_1)$ và $(p_2, q_2)$ đều là nghiệm thì $p_1 q_2 \equiv p_2 q_1 \pmod m$. Nếu $\frac{p_1}{q_1} \neq \frac{p_2}{q_2}$ thì điều này nghĩa là $|p_1 q_2 - p_2 q_1|$ ít nhất bằng $m$.

    Đề bài cho $1 \leq p, q \leq 10^9$, nên nếu cả $p_1, q_1$ lẫn $p_2, q_2$ đều không quá $10^9$ thì hiệu trên không quá $10^{18}$. Do đó khi $m > 10^{18}$, nghiệm $\frac{p}{q}$ với $1 \leq p, q \leq 10^9$ là duy nhất (xét như số hữu tỷ).

    Vậy bài toán quy về: cho $r$ modulo $m$, tìm $q$ bất kỳ sao cho $1 \leq q \leq 10^9$ và $qr \;\bmod\; m \leq 10^9$.

    Điều này thực chất giống như tìm $q$ làm cho $qr \bmod m$ nhỏ nhất với $1 \leq q \leq 10^9$.

    Với $qr = km + b$, ta cần tìm cặp $(q, m)$ sao cho $1 \leq q \leq 10^9$ và $qr - km \geq 0$ nhỏ nhất có thể.

    <!-- vi:them -->
    > **Ghi chú của người dịch:** Cặp cần tìm là $(q, k)$; $m$ đã biết.
    <!-- /vi:them -->

    Vì $m$ là hằng số, ta chia cho $m$ và phát biểu lại thành: tìm $q$ sao cho $1 \leq q \leq 10^9$ và $\frac{r}{m} q - k \geq 0$ nhỏ nhất có thể.

    Theo ngôn ngữ liên phân số, điều này nghĩa là $\frac{k}{q}$ là xấp xỉ Diophantine tốt nhất của $\frac{r}{m}$, và chỉ cần kiểm tra các giản phân trung gian dưới của $\frac{r}{m}$.

    === "Python"
        ```py
        # find Q that minimizes Q*r mod m for 1 <= k <= n < m 
        def mod_min(r, n, m):
            a = fraction(r, m)
            p, q = convergents(a)
            for i in range(2, len(q)):
                if i % 2 == 1 and (i + 1 == len(q) or q[i+1] > n):
                    t = (n - q[i-1]) // q[i]
                    return q[i-1] + t*q[i]
        ```

## Bài tập luyện tập { #practice-problems }

* [UVa OJ - Continued Fractions](https://onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=775)
* [ProjectEuler+ #64: Odd period square roots](https://www.hackerrank.com/contests/projecteuler/challenges/euler064/problem)
* [Codeforces Round #184 (Div. 2) - Continued Fractions](https://codeforces.com/contest/305/problem/B)
* [Codeforces Round #201 (Div. 1) - Doodle Jump](https://codeforces.com/contest/346/problem/E)
* [Codeforces Round #325 (Div. 1) - Alice, Bob, Oranges and Apples](https://codeforces.com/contest/585/problem/C)
* [POJ Founder Monthly Contest 2008.03.16 - A Modular Arithmetic Challenge](http://poj.org/problem?id=3530)
* [2019 Multi-University Training Contest 5 - fraction](http://acm.hdu.edu.cn/showproblem.php?pid=6624)
* [SnackDown 2019 Elimination Round - Election Bait](https://www.codechef.com/SNCKEL19/problems/EBAIT)
* [Code Jam 2019 round 2 - Continued Fraction](https://github.com/google/coding-competitions-archive/blob/main/codejam/2019/round_2/new_elements_part_2/statement.pdf)
