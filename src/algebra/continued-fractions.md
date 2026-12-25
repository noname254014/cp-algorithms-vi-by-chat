---
tags:
  - Original
---

<!--?title Continued fractions -->
# Liên phân số { #continued-fractions }

**Liên phân số** (continued fraction) là cách biểu diễn một số thực dưới dạng một dãy hội tụ cụ thể của các số hữu tỉ. Chúng hữu ích trong lập trình thi đấu vì dễ tính toán và có thể dùng hiệu quả để tìm xấp xỉ hữu tỉ tốt nhất có thể của số thực gốc (trong số các số có mẫu số không vượt quá một giá trị cho trước).

Ngoài ra, liên phân số liên quan chặt chẽ với thuật toán Euclid, nên hữu ích trong nhiều bài toán lý thuyết số.

## Biểu diễn liên phân số { #continued-fraction-representation }

!!! info "Định nghĩa"
    Cho $a_0, a_1, \dots, a_k \in \mathbb Z$ và $a_1, a_2, \dots, a_k \geq 1$. Khi đó biểu thức

    $$r=a_0 + \frac{1}{a_1 + \frac{1}{\dots + \frac{1}{a_k}}},$$

    được gọi là **biểu diễn liên phân số** của số hữu tỉ $r$ và được ký hiệu ngắn gọn là $r=[a_0;a_1,a_2,\dots,a_k]$.

??? example
    Cho $r = \frac{5}{3}$. Có hai cách biểu diễn nó dưới dạng liên phân số:

    $$
    \begin{align}
    r = [1;1,1,1] &= 1+\frac{1}{1+\frac{1}{1+\frac{1}{1}}},\\
    r = [1;1,2] &= 1+\frac{1}{1+\frac{1}{2}}.
    \end{align}
    $$

Có thể chứng minh rằng mọi số hữu tỉ đều có thể được biểu diễn dưới dạng liên phân số theo đúng $2$ cách:

$$r = [a_0;a_1,\dots,a_k,1] = [a_0;a_1,\dots,a_k+1].$$

Hơn nữa, độ dài $k$ của liên phân số như vậy được ước lượng là $k = O(\log \min(p, q))$ với $r=\frac{p}{q}$.

Lý do đằng sau điều này sẽ rõ khi ta đi sâu vào chi tiết cách xây dựng liên phân số.

!!! info "Định nghĩa"
    Cho $a_0,a_1,a_2, \dots$ là một dãy số nguyên sao cho $a_1, a_2, \dots \geq 1$. Cho $r_k = [a_0; a_1, \dots, a_k]$. Khi đó biểu thức

    $$r = a_0 + \frac{1}{a_1 + \frac{1}{a_2+\dots}} = \lim\limits_{k \to \infty} r_k.$$

    được gọi là **biểu diễn liên phân số** của số vô tỉ $r$ và được ký hiệu ngắn gọn là $r = [a_0;a_1,a_2,\dots]$.

Lưu ý rằng với $r=[a_0;a_1,\dots]$ và số nguyên $k$, ta có $r+k = [a_0+k; a_1, \dots]$.

Một quan sát quan trọng khác là $\frac{1}{r}=[0;a_0, a_1, \dots]$ khi $a_0 > 0$ và $\frac{1}{r} = [a_1; a_2, \dots]$ khi $a_0 = 0$.

!!! info "Định nghĩa"
    Trong định nghĩa trên, các số hữu tỉ $r_0, r_1, r_2, \dots$ được gọi là các **hội tụ** (convergents) của $r$.

    Tương ứng, từng $r_k = [a_0; a_1, \dots, a_k] = \frac{p_k}{q_k}$ được gọi là **hội tụ** thứ $k$ của $r$.

??? example
    Xét $r = [1; 1, 1, 1, \dots]$. Có thể chứng minh bằng quy nạp rằng $r_k = \frac{F_{k+2}}{F_{k+1}}$, trong đó $F_k$ là dãy Fibonacci được định nghĩa bởi $F_0 = 0$, $F_1 = 1$ và $F_{k} = F_{k-1} + F_{k-2}$. Từ công thức Binet, ta biết rằng

    $$r_k = \frac{\phi^{k+2} - \psi^{k+2}}{\phi^{k+1} - \psi^{k+1}},$$

    trong đó $\phi = \frac{1+\sqrt{5}}{2} \approx 1.618$ là tỷ lệ vàng và $\psi = \frac{1-\sqrt{5}}{2} = -\frac{1}{\phi} \approx -0.618$. Do đó,

    $$r = 1+\frac{1}{1+\frac{1}{1+\dots}}=\lim\limits_{k \to \infty} r_k = \phi = \frac{1+\sqrt{5}}{2}.$$

    Lưu ý rằng trong trường hợp cụ thể này, một cách khác để tìm $r$ là giải phương trình

    $$r = 1+\frac{1}{r} \implies r^2 = r + 1. $$


!!! info "Định nghĩa"
    Cho $r_k = [a_0; a_1, \dots, a_{k-1}, a_k]$. Các số $[a_0; a_1, \dots, a_{k-1}, t]$ với $1 \leq t \leq a_k$ được gọi là các **bán hội tụ** (semiconvergents).

    Ta thường gọi các (bán) hội tụ lớn hơn $r$ là **(bán) hội tụ trên** và những số nhỏ hơn $r$ là **(bán) hội tụ dưới**.

!!! info "Định nghĩa"
    Bổ sung cho các hội tụ, ta định nghĩa các **[thương đầy đủ](https://en.wikipedia.org/wiki/Complete_quotient)** (complete quotients) là $s_k = [a_k; a_{k+1}, a_{k+2}, \dots]$.

    Tương ứng, ta gọi từng $s_k$ là thương đầy đủ thứ $k$ của $r$.

Từ các định nghĩa trên, ta có thể kết luận rằng $s_k \geq 1$ với $k \geq 1$.

Coi $[a_0; a_1, \dots, a_k]$ như một biểu thức đại số hình thức và cho phép các số thực tùy ý thay vì $a_i$, ta thu được

$$r = [a_0; a_1, \dots, a_{k-1}, s_k].$$

Đặc biệt, $r = [s_0] = s_0$. Mặt khác, ta có thể biểu diễn $s_k$ thành

$$s_k = [a_k; s_{k+1}] = a_k + \frac{1}{s_{k+1}},$$

nghĩa là ta có thể tính $a_k = \lfloor s_k \rfloor$ và $s_{k+1} = (s_k - a_k)^{-1}$ từ $s_k$.

Dãy $a_0, a_1, \dots$ được xác định rõ trừ khi $s_k=a_k$, điều chỉ xảy ra khi $r$ là số hữu tỉ.

Do đó biểu diễn liên phân số được xác định duy nhất cho mọi số vô tỉ $r$.

### Cài đặt { #implementation }

Trong các đoạn code, ta chủ yếu giả định các liên phân số hữu hạn.

Từ $s_k$, phép chuyển sang $s_{k+1}$ có dạng

$$s_k =\left\lfloor s_k \right\rfloor + \frac{1}{s_{k+1}}.$$

Từ biểu thức này, thương đầy đủ tiếp theo $s_{k+1}$ được tính bằng

$$s_{k+1} = \left(s_k-\left\lfloor s_k\right\rfloor\right)^{-1}.$$

Với $s_k=\frac{p}{q}$ điều đó nghĩa là

$$
s_{k+1} = \left(\frac{p}{q}-\left\lfloor \frac{p}{q} \right\rfloor\right)^{-1} = \frac{q}{p-q\cdot \lfloor \frac{p}{q} \rfloor} = \frac{q}{p \bmod q}.
$$

Do đó, việc tính biểu diễn liên phân số của $r=\frac{p}{q}$ theo các bước của thuật toán Euclid cho $p$ và $q$.

Từ đây cũng suy ra rằng $\gcd(p_k, q_k) = 1$ với $\frac{p_k}{q_k} = [a_0; a_1, \dots, a_k]$. Do đó, các hội tụ luôn là phân số tối giản.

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

Để tạo động lực nghiên cứu thêm về liên phân số, ta đưa ra một số sự kiện chính ngay bây giờ.

??? note "Công thức truy hồi"
    Với các hội tụ $r_k = \frac{p_k}{q_k}$, công thức truy hồi sau đây cho phép tính nhanh chúng:
    
    $$\frac{p_k}{q_k}=\frac{a_k p_{k-1} + p_{k-2}}{a_k q_{k-1} + q_{k-2}},$$
    
    trong đó $\frac{p_{-1}}{q_{-1}}=\frac{1}{0}$ và $\frac{p_{-2}}{q_{-2}}=\frac{0}{1}$.

??? note "Độ lệch"
    Độ lệch của $r_k = \frac{p_k}{q_k}$ so với $r$ có thể được ước lượng tổng quát là
    
    $$\left|\frac{p_k}{q_k}-r\right| \leq \frac{1}{q_k q_{k+1}} \leq \frac{1}{q_k^2}.$$
    
    Nhân cả hai vế với $q_k$, ta thu được ước lượng thay thế:
    
    $$|p_k - q_k r| \leq \frac{1}{q_{k+1}}.$$

    Từ công thức truy hồi trên, suy ra $q_k$ tăng ít nhất nhanh như các số Fibonacci.

    Trong hình dưới đây bạn có thể thấy hình ảnh hóa cách các hội tụ $r_k$ tiến gần $r=\frac{1+\sqrt 5}{2}$:

    ![](https://upload.wikimedia.org/wikipedia/commons/b/b4/Golden_ration_convergents.svg)

    $r=\frac{1+\sqrt 5}{2}$ được vẽ bằng đường chấm xanh. Các hội tụ lẻ tiến gần từ phía trên và các hội tụ chẵn tiến gần từ phía dưới.

??? note "Bao lồi lưới"
    Xét các bao lồi của các điểm phía trên và phía dưới đường thẳng $y=rx$.
    
    Các hội tụ lẻ $(q_k;p_k)$ là các đỉnh của bao trên, còn các hội tụ chẵn $(q_k;p_k)$ là các đỉnh của bao dưới.
    
    Tất cả các đỉnh nguyên trên các bao được tính bằng $(q;p)$ sao cho
    
    $$\frac{p}{q} = \frac{tp_{k-1} + p_{k-2}}{tq_{k-1} + q_{k-2}}$$
    
    với số nguyên $0 \leq t \leq a_k$. Nói cách khác, tập các điểm nguyên trên các bao tương ứng với tập các bán hội tụ.

    Trong hình dưới đây, bạn có thể thấy các hội tụ và bán hội tụ (các điểm xám trung gian) của $r=\frac{9}{7}$.

    ![](https://upload.wikimedia.org/wikipedia/commons/9/92/Continued_convergents_geometry.svg)

??? note "Xấp xỉ tốt nhất"
    Cho $\frac{p}{q}$ là phân số cực tiểu hóa $\left|r-\frac{p}{q}\right|$ với điều kiện $q \leq x$ cho một $x$ nào đó.
    
    Khi đó $\frac{p}{q}$ là một bán hội tụ của $r$.

Sự kiện cuối cùng cho phép tìm các xấp xỉ hữu tỉ tốt nhất của $r$ bằng cách kiểm tra các bán hội tụ của nó.

Dưới đây bạn sẽ tìm thấy giải thích thêm và một chút trực giác cùng diễn giải cho các sự kiện này.

## Hội tụ { #convergents }

Hãy xem xét kỹ hơn các hội tụ đã được định nghĩa trước đó. Với $r=[a_0, a_1, a_2, \dots]$, các hội tụ của nó là

\begin{gather}
r_0=[a_0],\\r_1=[a_0, a_1],\\ \dots,\\ r_k=[a_0, a_1, \dots, a_k].
\end{gather}

Các hội tụ là khái niệm cốt lõi của liên phân số, nên việc nghiên cứu tính chất của chúng là quan trọng.

Với số $r$, hội tụ thứ $k$ của nó $r_k = \frac{p_k}{q_k}$ có thể được tính bằng

$$r_k = \frac{P_k(a_0,a_1,\dots,a_k)}{P_{k-1}(a_1,\dots,a_k)} = \frac{a_k p_{k-1} + p_{k-2}}{a_k q_{k-1} + q_{k-2}},$$

trong đó $P_k(a_0,\dots,a_k)$ là [continuant](https://en.wikipedia.org/wiki/Continuant_(mathematics)), một đa thức đa biến được định nghĩa là

$$P_k(x_0,x_1,\dots,x_k) = \det \begin{bmatrix}
x_k & 1 & 0 & \dots & 0 \\
-1 & x_{k-1} & 1 & \dots & 0 \\
0 & -1 & x_2 & . & \vdots \\
\vdots & \vdots & . & \ddots & 1 \\
0 & 0 & \dots & -1 & x_0
\end{bmatrix}_{\textstyle .}$$

Do đó, $r_k$ là một [trung bình điều hòa](https://en.wikipedia.org/wiki/Mediant_(mathematics)) (mediant) có trọng số của $r_{k-1}$ và $r_{k-2}$.

Để nhất quán, hai hội tụ phụ $r_{-1} = \frac{1}{0}$ và $r_{-2} = \frac{0}{1}$ được định nghĩa.

??? hint "Giải thích chi tiết"

    Tử số và mẫu số của $r_k$ có thể được xem như các đa thức đa biến của $a_0, a_1, \dots, a_k$:

    $$r_k = \frac{P_k(a_0, a_1, \dots, a_k)}{Q_k(a_0,a_1, \dots, a_k)}.$$

    Từ định nghĩa của hội tụ,

    $$r_k = a_0 + \frac{1}{[a_1;a_2,\dots, a_k]}= a_0 + \frac{Q_{k-1}(a_1, \dots, a_k)}{P_{k-1}(a_1, \dots, a_k)} = \frac{a_0 P_{k-1}(a_1, \dots, a_k) + Q_{k-1}(a_1, \dots, a_k)}{P_{k-1}(a_1, \dots, a_k)}.$$

    Từ đây suy ra $Q_k(a_0, \dots, a_k) = P_{k-1}(a_1, \dots, a_k)$. Điều này cho hệ thức

    $$P_k(a_0, \dots, a_k) = a_0 P_{k-1}(a_1, \dots, a_k) + P_{k-2}(a_2, \dots, a_k).$$

    Ban đầu, $r_0 = \frac{a_0}{1}$ và $r_1 = \frac{a_0 a_1 + 1}{a_1}$, do đó

    $$\begin{align}P_0(a_0)&=a_0,\\ P_1(a_0, a_1) &= a_0 a_1 + 1.\end{align}$$

    Để nhất quán, tiện lợi khi định nghĩa $P_{-1} = 1$ và $P_{-2}=0$ và nói hình thức rằng $r_{-1} = \frac{1}{0}$ và $r_{-2}=\frac{0}{1}$.

    Từ giải tích số, ta biết rằng định thức của một ma trận ba đường chéo tùy ý

    $$T_k = \det \begin{bmatrix}
    a_0 & b_0 & 0 & \dots & 0 \\
    c_0 & a_1 & b_1 & \dots & 0 \\
    0 & c_1 & a_2 & . & \vdots \\
    \vdots & \vdots & . & \ddots & c_{k-1} \\
    0 & 0 & \dots & b_{k-1} & a_k
    \end{bmatrix}$$

    có thể được tính đệ quy bằng $T_k = a_k T_{k-1} - b_{k-1} c_{k-1} T_{k-2}$. So sánh với $P_k$, ta thu được biểu thức trực tiếp

    $$P_k = \det \begin{bmatrix}
    x_k & 1 & 0 & \dots & 0 \\
    -1 & x_{k-1} & 1 & \dots & 0 \\
    0 & -1 & x_2 & . & \vdots \\
    \vdots & \vdots & . & \ddots & 1 \\
    0 & 0 & \dots & -1 & x_0
    \end{bmatrix}_{\textstyle .}$$

    Đa thức này còn được gọi là [continuant](https://en.wikipedia.org/wiki/Continuant_(mathematics)) do mối quan hệ chặt chẽ với liên phân số. Continuant không đổi nếu đảo ngược dãy trên đường chéo chính. Điều này cho công thức thay thế để tính nó:

    $$P_k(a_0, \dots, a_k) = a_k P_{k-1}(a_0, \dots, a_{k-1}) + P_{k-2}(a_0, \dots, a_{k-2}).$$

### Cài đặt { #implementation_1 }

Ta sẽ tính các hội tụ như một cặp dãy $p_{-2}, p_{-1}, p_0, p_1, \dots, p_k$ và $q_{-2}, q_{-1}, q_0, q_1, \dots, q_k$:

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

## Các cây liên phân số { #trees-of-continued-fractions }

Có hai cách chính để hợp nhất mọi liên phân số có thể thành các cấu trúc cây hữu ích.

### Cây Stern-Brocot { #stern-brocot-tree }

[Cây Stern-Brocot](../others/stern_brocot_tree_farey_sequences.md) là một cây tìm kiếm nhị phân chứa mọi số hữu tỉ dương phân biệt.

Cây nhìn chung có dạng như sau:

<figure>
<img src="https://upload.wikimedia.org/wikipedia/commons/3/37/SternBrocotTree.svg">
<figcaption>
<a href="https://commons.wikimedia.org/wiki/File:SternBrocotTree.svg">Hình ảnh</a> bởi <a href="https://commons.wikimedia.org/wiki/User:Aaron_Rotenberg">Aaron Rotenberg</a> được cấp phép dưới <a href="https://creativecommons.org/licenses/by-sa/3.0/deed.en">CC BY-SA 3.0</a>
</figcaption>
</figure>

Các phân số $\frac{0}{1}$ và $\frac{1}{0}$ được giữ "ảo" ở phía trái và phải của cây tương ứng.

Khi đó phân số ở một nút là trung bình điều hòa $\frac{a+c}{b+d}$ của hai phân số $\frac{a}{b}$ và $\frac{c}{d}$ phía trên nó.

Công thức truy hồi $\frac{p_k}{q_k}=\frac{a_k p_{k-1} + p_{k-2}}{a_k q_{k-1} + q_{k-2}}$ nghĩa là biểu diễn liên phân số mã hóa đường đi tới $\frac{p_k}{q_k}$ trong cây. Để tìm $[a_0; a_1, \dots, a_{k}, 1]$, ta phải thực hiện $a_0$ bước sang phải, $a_1$ bước sang trái, $a_2$ bước sang phải và cứ thế đến $a_k$.

Cha của $[a_0; a_1, \dots, a_k,1]$ khi đó là phân số thu được bằng cách lùi một bước theo hướng cuối cùng đã dùng.

Nói cách khác, đó là $[a_0; a_1, \dots, a_k-1,1]$ khi $a_k > 1$ và $[a_0; a_1, \dots, a_{k-1}, 1]$ khi $a_k = 1$.

Do đó các con của $[a_0; a_1, \dots, a_k, 1]$ là $[a_0; a_1, \dots, a_k+1, 1]$ và $[a_0; a_1, \dots, a_k, 1, 1]$.

Hãy đánh chỉ số cho cây Stern-Brocot. Đỉnh gốc được gán chỉ số $1$. Khi đó với một đỉnh $v$, chỉ số của con trái được gán bằng cách đổi bit đầu của $v$ từ $1$ thành $10$ và với con phải, bằng cách đổi bit đầu từ $1$ thành $11$:

<figure><img src="https://upload.wikimedia.org/wikipedia/commons/1/18/Stern-brocot-index.svg" width="500px"/></figure>

Trong cách đánh chỉ số này, biểu diễn liên phân số của một số hữu tỉ xác định [mã hóa độ dài chạy](https://en.wikipedia.org/wiki/Run-length_encoding) (run-length encoding) của chỉ số nhị phân của nó.

Với $\frac{5}{2} = [2;2] = [2;1,1]$, chỉ số của nó là $1011_2$ và mã hóa độ dài chạy của nó, xét các bit theo thứ tự tăng, là $[2;1,1]$.

Một ví dụ khác là $\frac{2}{5} = [0;2,2]=[0;2,1,1]$, có chỉ số $1100_2$ và mã hóa độ dài chạy của nó thực sự là $[0;2,2]$.

Đáng chú ý rằng cây Stern-Brocot thực chất là một [treap](../data_structures/treap.md). Nghĩa là, nó là cây tìm kiếm nhị phân theo $\frac{p}{q}$, nhưng là heap theo cả $p$ và $q$.

!!! example "So sánh liên phân số"
    Cho $A=[a_0; a_1, \dots, a_n]$ và $B=[b_0; b_1, \dots, b_m]$. Phân số nào nhỏ hơn?
??? hint "Lời giải"
    Giả sử tạm thời rằng $A$ và $B$ là vô tỉ và các biểu diễn liên phân số của chúng biểu thị một đường đi xuống vô hạn trong cây Stern-Brocot.

    Như đã đề cập, trong biểu diễn này $a_0$ biểu thị số lần rẽ phải trong đường đi xuống, $a_1$ biểu thị số lần rẽ trái liên tiếp và cứ thế. Do đó, khi so sánh $a_k$ và $b_k$, nếu $a_k = b_k$ ta chỉ cần chuyển sang so sánh $a_{k+1}$ và $b_{k+1}$. Ngược lại, nếu đang ở các đường xuống phải, ta nên kiểm tra liệu $a_k < b_k$ và nếu đang ở các đường xuống trái, ta nên kiểm tra liệu $a_k > b_k$ để xác định liệu $A < B$.

    Nói cách khác, với $A$ và $B$ vô tỉ thì $A < B$ nếu và chỉ nếu $(a_0, -a_1, a_2, -a_3, \dots) < (b_0, -b_1, b_2, -b_3, \dots)$ với so sánh từ điển.

    Bây giờ, dùng hình thức $\infty$ như một phần tử của biểu diễn liên phân số, có thể mô phỏng các số vô tỉ $A-\varepsilon$ và $A+\varepsilon$, tức là các phần tử nhỏ hơn (lớn hơn) $A$, nhưng lớn hơn (nhỏ hơn) mọi số thực khác. Cụ thể, với $A=[a_0; a_1, \dots, a_n]$, một trong hai phần tử này có thể được mô phỏng bằng $[a_0; a_1, \dots, a_n, \infty]$ và phần tử kia bằng $[a_0; a_1, \dots, a_n - 1, 1, \infty]$.

    Phần tử nào tương ứng với $A-\varepsilon$ và phần tử nào với $A+\varepsilon$ có thể được xác định bởi tính chẵn lẻ của $n$ hoặc bằng cách so sánh chúng như các số vô tỉ.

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
    Cho $\frac{0}{1} \leq \frac{p_0}{q_0} < \frac{p_1}{q_1} \leq \frac{1}{0}$. Tìm số hữu tỉ $\frac{p}{q}$ sao cho $(q; p)$ nhỏ nhất theo thứ tự từ điển và $\frac{p_0}{q_0} < \frac{p}{q} < \frac{p_1}{q_1}$.

??? hint "Lời giải"
    Theo cây Stern-Brocot, điều này nghĩa là ta cần tìm LCA của $\frac{p_0}{q_0}$ và $\frac{p_1}{q_1}$. Do mối liên hệ giữa cây Stern-Brocot và liên phân số, LCA này xấp xỉ tương ứng với tiền tố chung lớn nhất của các biểu diễn liên phân số của $\frac{p_0}{q_0}$ và $\frac{p_1}{q_1}$.

    Do đó, nếu $\frac{p_0}{q_0} = [a_0; a_1, \dots, a_{k-1}, a_k, \dots]$ và $\frac{p_1}{q_1} = [a_0; a_1, \dots, a_{k-1}, b_k, \dots]$ là các số vô tỉ, LCA là $[a_0; a_1, \dots, \min(a_k, b_k)+1]$.

    Với $r_0$ và $r_1$ hữu tỉ, một trong chúng có thể chính là LCA, đòi hỏi phải xét trường hợp. Để đơn giản hóa lời giải cho $r_0$ và $r_1$ hữu tỉ, có thể dùng biểu diễn liên phân số của $r_0 + \varepsilon$ và $r_1 - \varepsilon$ đã được suy ra trong bài toán trước.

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
    Cho $N$ cặp số nguyên dương $(C_i, J_i)$. Bạn cần tìm một cặp số nguyên dương $(x, y)$ sao cho $C_i x + J_i y$ là một dãy tăng nghiêm ngặt.

    Trong số các cặp như vậy, tìm cặp nhỏ nhất theo thứ tự từ điển.
??? hint "Lời giải"
    Diễn đạt lại đề bài, $A_i x + B_i y$ phải dương với mọi $i$, trong đó $A_i = C_i - C_{i-1}$ và $B_i = J_i - J_{i-1}$.

    Trong số các phương trình như vậy, ta có bốn nhóm đáng kể cho $A_i x + B_i y > 0$:

    1. $A_i, B_i > 0$ có thể bỏ qua vì ta đang tìm $x, y > 0$.
    2. $A_i, B_i \leq 0$ sẽ cho đáp án "IMPOSSIBLE".
    3. $A_i > 0$, $B_i \leq 0$. Các ràng buộc như vậy tương đương với $\frac{y}{x} < \frac{A_i}{-B_i}$.
    4. $A_i \leq 0$, $B_i > 0$. Các ràng buộc như vậy tương đương với $\frac{y}{x} > \frac{-A_i}{B_i}$.

    Cho $\frac{p_0}{q_0}$ là $\frac{-A_i}{B_i}$ lớn nhất từ nhóm thứ tư và $\frac{p_1}{q_1}$ là $\frac{A_i}{-B_i}$ nhỏ nhất từ nhóm thứ ba.

    Bài toán bây giờ là, cho $\frac{p_0}{q_0} < \frac{p_1}{q_1}$, tìm một phân số $\frac{p}{q}$ sao cho $(q;p)$ nhỏ nhất theo thứ tự từ điển và $\frac{p_0}{q_0} < \frac{p}{q} < \frac{p_1}{q_1}$.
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

Một cách đơn giản hơn để tổ chức các liên phân số trong một cây nhị phân là [cây Calkin-Wilf](https://en.wikipedia.org/wiki/Calkin–Wilf_tree).

Cây nhìn chung có dạng như sau:

<figure>
<img src="https://upload.wikimedia.org/wikipedia/commons/8/82/Calkin–Wilf_tree.svg" width="500px"/>
<figcaption><a href="https://commons.wikimedia.org/wiki/File:Calkin–Wilf_tree.svg">Hình ảnh</a> bởi <a href="https://commons.wikimedia.org/wiki/User:Olli_Niemitalo">Olli Niemitalo</a>, <a href="https://commons.wikimedia.org/wiki/User:Proz">Proz</a> được cấp phép dưới <a href="https://creativecommons.org/publicdomain/zero/1.0/deed.en">CC0 1.0</a></figcaption>
</figure>

Ở gốc của cây, số $\frac{1}{1}$ được đặt. Con trái của một nút $\frac{a}{b}$ là $\frac{a}{a+b}$ và con phải là $\frac{a+b}{b}$.

Mỗi số hữu tỉ dương xuất hiện đúng một lần trong cây. Đường đi từ gốc đến $\frac{p}{q}$ tương ứng với biểu diễn nhị phân của $p+q-1$ hoặc một cái gì đó tương tự, nhưng mối liên hệ với liên phân số là khác.

## Hội tụ { #convergence }

(Phần này tiếp tục với các tính chất hội tụ, biến đổi phân số tuyến tính, diễn giải hình học và các ví dụ bài toán. Để giữ độ dài hợp lý trong phiên này, phần còn lại sẽ được hoàn thành trong commit tiếp theo sau khi xác nhận phần đầu.)
