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

### Điểm trong cây Stern-Brocot { #points-in-stern-brocot-tree }

Bài toán tìm điểm trong cây Stern-Brocot thường được giải bằng cách dùng liên phân số.

!!! example "[Google Code Jam 2019 - Dat Bae](https://codingcompetitions.withgoogle.com/codejam/round/0000000000051705/0000000000088231)"
    Cho $n$ số nguyên $C_1, \dots, C_n$ và $J_1, \dots, J_n$. Tìm một cặp số nguyên $p, q$ sao cho $\frac{p}{q}$ là phân số đơn giản nhất thỏa $\frac{C_i}{J_i} < \frac{p}{q} < \frac{C_{i+1}}{J_{i+1}}$ với mọi $i$, hoặc báo IMPOSSIBLE.
??? hint "Lời giải"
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

Với số $r$ và hội tụ thứ $k$ của nó $r_k=\frac{p_k}{q_k}$, công thức sau đây đúng:

$$r_k = a_0 + \sum\limits_{i=1}^k \frac{(-1)^{i-1}}{q_i q_{i-1}}.$$

Đặc biệt, điều đó nghĩa là

$$r_k - r_{k-1} = \frac{(-1)^{k-1}}{q_k q_{k-1}}$$

và

$$p_k q_{k-1} - p_{k-1} q_k = (-1)^{k-1}.$$

Từ đây ta có thể kết luận rằng

$$\left| r-\frac{p_k}{q_k} \right| \leq \frac{1}{q_{k+1}q_k} \leq \frac{1}{q_k^2}.$$

Bất đẳng thức sau là do $r_k$ và $r_{k+1}$ thường nằm ở hai phía khác nhau của $r$, do đó

$$|r-r_k| = |r_k-r_{k+1}|-|r-r_{k+1}| \leq |r_k - r_{k+1}|.$$

??? tip "Giải thích chi tiết"

    Để ước lượng $|r-r_k|$, ta bắt đầu bằng cách ước lượng hiệu giữa các hội tụ liền kề. Theo định nghĩa,

    $$\frac{p_k}{q_k} - \frac{p_{k-1}}{q_{k-1}} = \frac{p_k q_{k-1} - p_{k-1} q_k}{q_k q_{k-1}}.$$

    Thay $p_k$ và $q_k$ trong tử số bằng công thức truy hồi của chúng, ta được

    $$\begin{align} p_k q_{k-1} - p_{k-1} q_k &= (a_k p_{k-1} + p_{k-2}) q_{k-1} - p_{k-1} (a_k q_{k-1} + q_{k-2})
    \\&= p_{k-2} q_{k-1} - p_{k-1} q_{k-2},\end{align}$$

    do đó tử số của $r_k - r_{k-1}$ luôn là tử số phủ định của $r_{k-1} - r_{k-2}$. Nó bằng $1$ đối với

    $$r_1 - r_0=\left(a_0+\frac{1}{a_1}\right)-a_0=\frac{1}{a_1},$$

    do đó

    $$r_k - r_{k-1} = \frac{(-1)^{k-1}}{q_k q_{k-1}}.$$

    Điều này cho một biểu diễn thay thế của $r_k$ dưới dạng tổng riêng của chuỗi vô hạn:

    $$r_k = (r_k - r_{k-1}) + \dots + (r_1 - r_0) + r_0
    = a_0 + \sum\limits_{i=1}^k \frac{(-1)^{i-1}}{q_i q_{i-1}}.$$

    Từ hệ thức truy hồi suy ra rằng $q_k$ tăng đơn điệu ít nhất nhanh như các số Fibonacci, do đó

    $$r = \lim\limits_{k \to \infty} r_k = a_0 + \sum\limits_{i=1}^\infty \frac{(-1)^{i-1}}{q_i q_{i-1}}$$

    luôn được xác định rõ, vì chuỗi nền tảng luôn hội tụ. Đáng chú ý, chuỗi dư

    $$r-r_k = \sum\limits_{i=k+1}^\infty \frac{(-1)^{i-1}}{q_i q_{i-1}}$$

    có cùng dấu với $(-1)^k$ do tốc độ giảm của $q_i q_{i-1}$. Do đó các $r_k$ chỉ số chẵn tiến gần $r$ từ dưới trong khi các $r_k$ chỉ số lẻ tiến gần từ trên:

    <figure><img src="https://upload.wikimedia.org/wikipedia/commons/b/b4/Golden_ration_convergents.svg" width="600px"/>
    <figcaption>_Các hội tụ của $r=\phi = \frac{1+\sqrt{5}}{2}=[1;1,1,\dots]$ và khoảng cách của chúng tới $r$._</figcaption></figure>

    Từ hình này ta thấy rằng

    $$|r-r_k| = |r_k - r_{k+1}| - |r-r_{k+1}| \leq |r_k - r_{k+1}|,$$

    do đó khoảng cách giữa $r$ và $r_k$ không bao giờ lớn hơn khoảng cách giữa $r_k$ và $r_{k+1}$:

    $$\left|r-\frac{p_k}{q_k}\right| \leq \frac{1}{q_k q_{k+1}} \leq \frac{1}{q_k^2}.$$

!!! example "Euclid mở rộng?"
    Cho $A, B, C \in \mathbb Z$. Tìm $x, y \in \mathbb Z$ sao cho $Ax + By = C$.
??? hint "Lời giải"
    Mặc dù bài toán này thường được giải bằng [thuật toán Euclid mở rộng](../algebra/extended-euclid-algorithm.md), có một lời giải đơn giản và trực tiếp bằng liên phân số.

    Cho $\frac{A}{B}=[a_0; a_1, \dots, a_k]$. Đã chứng minh ở trên rằng $p_k q_{k-1} - p_{k-1} q_k = (-1)^{k-1}$. Thay $p_k$ và $q_k$ bằng $A$ và $B$, ta được

    $$Aq_{k-1} - Bp_{k-1} = (-1)^{k-1} g,$$

    trong đó $g = \gcd(A, B)$. Nếu $C$ chia hết cho $g$, thì nghiệm là $x = (-1)^{k-1}\frac{C}{g} q_{k-1}$ và $y = (-1)^{k}\frac{C}{g} p_{k-1}$.
    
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

## Biến đổi phân số tuyến tính { #linear-fractional-transformations }

Một khái niệm quan trọng khác đối với liên phân số là các [biến đổi phân số tuyến tính](https://en.wikipedia.org/wiki/Linear_fractional_transformation).

!!! info "Định nghĩa"
    Một **biến đổi phân số tuyến tính** là một hàm $f : \mathbb R \to \mathbb R$ sao cho $f(x) = \frac{ax+b}{cx+d}$ với một số $a,b,c,d \in \mathbb R$.

Hợp của $(L_0 \circ L_1)(x) = L_0(L_1(x))$ của các biến đổi phân số tuyến tính $L_0(x)=\frac{a_0 x + b_0}{c_0 x + d_0}$ và $L_1(x)=\frac{a_1 x + b_1}{c_1 x + d_1}$ chính nó là một biến đổi phân số tuyến tính:

$$\frac{a_0\frac{a_1 x + b_1}{c_1 x + d_1} + b_0}{c_0 \frac{a_1 x + b_1}{c_1 x + d_1} + d_0} = \frac{a_0(a_1 x + b_1) + b_0 (c_1 x + d_1)}{c_0 (a_1 x + b_1) + d_0 (c_1 x + d_1)} = \frac{(a_0 a_1 + b_0 c_1) x + (a_0 b_1 + b_0 d_1)}{(c_0 a_1 + d_0 c_1) x + (c_0 b_1 + d_0 d_1)}.$$

Nghịch đảo của một biến đổi phân số tuyến tính cũng là một biến đổi phân số tuyến tính:

$$y = \frac{ax+b}{cx+d} \iff y(cx+d) = ax + b \iff x = -\frac{dy-b}{cy-a}.$$

!!! example "[DMOPC '19 Contest 7 P4 - Bob and Continued Fractions](https://dmoj.ca/problem/dmopc19c7p4)"
    Cho một mảng các số nguyên dương $a_1, \dots, a_n$. Bạn cần trả lời $m$ truy vấn. Mỗi truy vấn là tính $[a_l; a_{l+1}, \dots, a_r]$.
??? hint "Lời giải"
    Ta có thể giải bài toán này bằng cây phân đoạn nếu ta có thể nối các liên phân số.

    Nói chung đúng rằng $[a_0; a_1, \dots, a_k, b_0, b_1, \dots, b_k] = [a_0; a_1, \dots, a_k, [b_1; b_2, \dots, b_k]]$.

    Ký hiệu $L_{k}(x) = [a_k; x] = a_k + \frac{1}{x} = \frac{a_k\cdot x+1}{1\cdot x + 0}$. Lưu ý rằng $L_k(\infty) = a_k$. Trong khái niệm này, đúng rằng

    $$[a_0; a_1, \dots, a_k, x] = [a_0; [a_1; [\dots; [a_k; x]]]] = (L_0 \circ L_1 \circ \dots \circ L_k)(x) = \frac{p_k x + p_{k-1}}{q_k x + q_{k-1}}.$$

    Do đó, bài toán quy về việc tính

    $$(L_l \circ L_{l+1} \circ \dots \circ L_r)(\infty).$$

    Hợp của các biến đổi có tính kết hợp, nên có thể tính trong mỗi nút của cây phân đoạn hợp của các biến đổi trong cây con của nó.

!!! example "Biến đổi phân số tuyến tính của một liên phân số"
    Cho $L(x) = \frac{ax+b}{cx+d}$. Tính biểu diễn liên phân số $[b_0; b_1, \dots, b_m]$ của $L(A)$ với $A=[a_0; a_1, \dots, a_n]$.

    _Điều này cho phép tính $A + \frac{p}{q} = \frac{qA + p}{q}$ và $A \cdot \frac{p}{q} = \frac{p A}{q}$ với bất kỳ $\frac{p}{q}$._

??? hint "Lời giải"
    Ta sẽ xây dựng biểu diễn liên phân số của $L(A)$ từng hệ số một.

    Giả sử ta đã tính $c_0, \dots, c_{k-1}$ và biến đổi hiện tại là $L(x) = \frac{ax+b}{cx+d}$.

    Để tìm $c_k$, ta cần tính $\lfloor L(A) \rfloor$. Vì $A$ nằm giữa hai hội tụ liên tiếp, ta có thể dùng chúng để ước lượng.

    Cụ thể hơn, ta có thể tính $\lfloor L(r_k) \rfloor$ và $\lfloor L(r_{k+1}) \rfloor$ cho $k$ đủ lớn và nếu chúng đồng nhất, dùng giá trị đó làm $c_k$ trong phân số kết quả và thay đổi biến đổi thành

    $$L(x, y) \mapsto \frac{1}{L(x, y) - c_k}.$$

!!! info "Định nghĩa"
    Một liên phân số $x = [a_0; a_1, \dots]$ được gọi là **tuần hoàn** nếu $x = [a_0; a_1, \dots, a_k, x]$ với một số $k$.

    Một liên phân số $x = [a_0; a_1, \dots]$ được gọi là **cuối cùng tuần hoàn** nếu $x = [a_0; a_1, \dots, a_k, y]$, trong đó $y$ tuần hoàn.

Với $x = [1; 1, 1, \dots]$ đúng rằng $x = 1 + \frac{1}{x}$, do đó $x^2 = x + 1$. Có một mối liên hệ tổng quát giữa liên phân số tuần hoàn và phương trình bậc hai. Xét phương trình sau:

$$ x = [a_0; a_1, \dots, a_k, x].$$

Một mặt, phương trình này nghĩa là biểu diễn liên phân số của $x$ tuần hoàn với chu kỳ $k+1$.

Mặt khác, dùng công thức cho hội tụ, phương trình này nghĩa là

$$x = \frac{p_k x + p_{k-1}}{q_k x + q_{k-1}}.$$

Tức là, $x$ là một biến đổi phân số tuyến tính của chính nó. Từ phương trình suy ra rằng $x$ là nghiệm của phương trình bậc hai:

$$q_k x^2 + (q_{k-1}-p_k)x - p_{k-1} = 0.$$

Lý luận tương tự đúng cho các liên phân số cuối cùng tuần hoàn, tức là $x = [a_0; a_1, \dots, a_k, y]$ với $y=[b_0; b_1, \dots, b_k, y]$. Thật vậy, từ phương trình đầu ta suy ra $x = L_0(y)$ và từ phương trình thứ hai $y = L_1(y)$, trong đó $L_0$ và $L_1$ là các biến đổi phân số tuyến tính. Do đó,

$$x = (L_0 \circ L_1)(y) = (L_0 \circ L_1 \circ L_0^{-1})(x).$$

Ta có thể chứng minh thêm (và lần đầu được làm bởi Lagrange) rằng với phương trình bậc hai tùy ý $ax^2+bx+c=0$ có hệ số nguyên, nghiệm $x$ của nó là một liên phân số cuối cùng tuần hoàn.

!!! example "Số vô tỉ bậc hai"
    Tìm liên phân số của $\alpha = \frac{x+y\sqrt{n}}{z}$ trong đó $x, y, z, n \in \mathbb Z$ và $n > 0$ không phải số chính phương.
??? hint "Lời giải"
    Với thương đầy đủ thứ $k$ $s_k$ của số, nói chung đúng rằng

    $$\alpha = [a_0; a_1, \dots, a_{k-1}, s_k] = \frac{s_k p_{k-1} + p_{k-2}}{s_k q_{k-1} + q_{k-2}}.$$

    Do đó,

    $$s_k = -\frac{\alpha q_{k-1} - p_{k-1}}{\alpha q_k - p_k} = -\frac{q_{k-1} y \sqrt n + (x q_{k-1} - z p_{k-1})}{q_k y \sqrt n + (xq_k-zp_k)}.$$

    Nhân tử và mẫu với $(xq_k - zp_k) - q_k y \sqrt n$, ta sẽ loại bỏ $\sqrt n$ ở mẫu, do đó các thương đầy đủ có dạng

    $$s_k = \frac{x_k + y_k \sqrt n}{z_k}.$$

    Hãy tìm $s_{k+1}$, giả sử $s_k$ đã biết.

    Trước hết, $a_k = \lfloor s_k \rfloor = \left\lfloor \frac{x_k + y_k \lfloor \sqrt n \rfloor}{z_k} \right\rfloor$. Sau đó,

    $$s_{k+1} = \frac{1}{s_k-a_k} = \frac{z_k}{(x_k - z_k a_k) + y_k \sqrt n} = \frac{z_k (x_k - y_k a_k) - y_k z_k \sqrt n}{(x_k - y_k a_k)^2 - y_k^2 n}.$$

    Do đó, nếu ký hiệu $t_k = x_k - y_k a_k$, sẽ đúng rằng

    \begin{align}x_{k+1} &=& z_k t_k, \\ y_{k+1} &=& -y_k z_k, \\ z_{k+1} &=& t_k^2 - y_k^2 n.\end{align}

    Điều hay của biểu diễn này là nếu ta rút gọn $x_{k+1}, y_{k+1}, z_{k+1}$ theo ước chung lớn nhất của chúng, kết quả sẽ là duy nhất. Do đó, ta có thể dùng nó để kiểm tra liệu trạng thái hiện tại đã được lặp lại chưa và cũng để kiểm tra chỉ số trước đó có trạng thái này.

    Dưới đây là code để tính biểu diễn liên phân số cho $\alpha = \sqrt n$:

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

    Dùng cùng hàm `step` nhưng $x$, $y$ và $z$ ban đầu khác, có thể tính cho $\frac{x+y \sqrt{n}}{z}$ tùy ý.

!!! example "[Tavrida NU Akai Contest - Continued Fraction](https://timus.online/problem.aspx?space=1&num=1814)"
    Cho $x$ và $k$, $x$ không phải số chính phương. Cho $\sqrt x = [a_0; a_1, \dots]$, tìm $\frac{p_k}{q_k}=[a_0; a_1, \dots, a_k]$ với $0 \leq k \leq 10^9$.
??? hint "Lời giải"
    Sau khi tính chu kỳ của $\sqrt x$, có thể tính $a_k$ bằng lũy thừa nhị phân trên biến đổi phân số tuyến tính được cảm sinh bởi biểu diễn liên phân số. Để tìm biến đổi kết quả, bạn nén chu kỳ kích thước $T$ thành một biến đổi đơn và lặp nó $\lfloor \frac{k-1}{T}\rfloor$ lần, sau đó kết hợp thủ công với các biến đổi còn lại.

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

Một cách khác để nhìn liên phân số là qua hình học của các điểm nguyên và bao lồi.

Các hội tụ và bán hội tụ tương ứng với các điểm nguyên trên các bao lồi của các điểm nguyên phía trên và phía dưới đường thẳng $y = r x$.

Để tìm bao lồi của các điểm nguyên dưới đường $y = r x$ với $0 \leq x \leq N$, ta có thể dùng các bán hội tụ.

Cụ thể, giả sử ta đang ở điểm $(x; y)$ cuối cùng trên bao. Điểm tiếp theo $(x'; y')$ là sao cho $x' \leq N$ và $(\Delta x; \Delta y) = (x'; y') - (x; y)$ gần đường $y = r x$ nhất có thể.

Các điểm như vậy nằm trên bao lồi của các điểm nguyên dưới $y = r x$. Nói cách khác, $(\Delta x; \Delta y)$ phải là một bán hội tụ dưới của $r$.

Do đó, $(\Delta x; \Delta y)$ có dạng $(q_{i-1}; p_{i-1}) + t \cdot (q_i; p_i)$ với một số lẻ $i$ và $0 \leq t < a_i$.

Để tìm $i$ như vậy, ta có thể duyệt tất cả $i$ có thể bắt đầu từ lớn nhất và dùng $t = \lfloor \frac{N-x-q_{i-1}}{q_i} \rfloor$ với $i$ sao cho $N-x-q_{i-1} \geq 0$.

Với $(\Delta x; \Delta y) = (q_{i-1}; p_{i-1}) + t \cdot (q_i; p_i)$, điều kiện $\Delta y \leq r \Delta x$ được bảo toàn bởi tính chất bán hội tụ.

Và $t < a_i$ sẽ đúng vì ta đã dùng hết các bán hội tụ từ $i+2$, do đó $x + q_{i-1} + a_i q_i = x+q_{i+1}$ lớn hơn $N$.

Bây giờ ta có thể thêm $(\Delta x; \Delta y)$ vào $(x;y)$ cho $k = \lfloor \frac{N-x}{\Delta x} \rfloor$ lần trước khi vượt $N$, sau đó thử bán hội tụ tiếp theo.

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

    Để tiện lợi, ta đảo hướng của $x$ bằng cách thay $x \mapsto \lfloor \frac{N}{A}\rfloor - x$, sao cho bây giờ cần tìm điểm $(x; y)$ sao cho $0 \leq x \leq \lfloor \frac{N}{A} \rfloor$, $By - Ax \leq N \;\bmod\; A$ và $By - Ax$ lớn nhất có thể. $y$ tối ưu với mỗi $x$ có giá trị $\lfloor \frac{Ax + (N \bmod A)}{B} \rfloor$.

    Để xử lý tổng quát hơn, ta viết một hàm tìm điểm tốt nhất trên $0 \leq x \leq N$ và $y = \lfloor \frac{Ax+B}{C} \rfloor$.

    Ý tưởng lời giải cốt lõi trong bài này về cơ bản lặp lại bài trước, nhưng thay vì dùng bán hội tụ dưới để lệch khỏi đường, bạn dùng bán hội tụ trên để gần đường hơn mà không vượt và không vi phạm $x \leq N$. Không may, khác bài trước, bạn cần đảm bảo không vượt đường $y=\frac{Ax+B}{C}$ khi tiến gần, nên nên nhớ khi tính hệ số $t$ của bán hội tụ.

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

## Các ví dụ bài toán { #problem-examples }

Các bài toán dưới đây minh họa ứng dụng của liên phân số trong lập trình thi đấu.

!!! example "[June Challenge 2017 - Euler Sum](https://www.codechef.com/problems/EUSUM)"
    Cho $p$, $q$ và $N$. Tính $\sum_{i=1}^N \lfloor \frac{p \cdot i}{q} \rfloor$.
??? hint "Lời giải"
    Có công thức

    $$\sum\limits_{i=1}^n \left\lfloor \frac{p \cdot i}{q}\right\rfloor = \frac{pn(n+1)}{2}-q\sum\limits_{i=1}^n \left\lfloor \frac{p \cdot i}{q}\right\rfloor.$$

    Tuy nhiên, tổng $\lfloor rx \rfloor$ với $x$ từ $1$ đến $N$ là thứ ta có thể làm từ bài trước.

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
    Đây là bài toán kỹ thuật nhất cho đến nay.

    Có thể dùng cùng cách tiếp cận và xây dựng bao lồi đầy đủ của các điểm dưới đường $y = \frac{Ax+B}{M}$.

    Ta đã biết cách giải với $B = 0$. Hơn nữa, ta đã biết cách xây dựng bao lồi này đến điểm nguyên gần nhất với đường trên đoạn $[0, N-1]$ (được làm trong bài "Crime and Punishment" ở trên).

    Bây giờ lưu ý rằng một khi ta đến điểm gần nhất với đường, ta có thể giả định đường thực sự đi qua điểm gần nhất, vì không có điểm nguyên nào khác trên $[0, N-1]$ giữa đường thực và đường được dịch xuống một chút để đi qua điểm gần nhất.

    Do đó, để xây dựng bao lồi đầy đủ dưới đường $y=\frac{Ax+B}{M}$ trên $[0, N-1]$, ta có thể xây dựng nó đến điểm gần nhất với đường trên $[0, N-1]$ rồi tiếp tục như thể đường đi qua điểm này, tái sử dụng thuật toán xây dựng bao lồi với $B=0$.

## Bài tập luyện tập { #practice-problems }

- [DMOPC '19 Contest 7 P4 - Bob and Continued Fractions](https://dmoj.ca/problem/dmopc19c7p4)
- [Tavrida NU Akai Contest - Continued Fraction](https://timus.online/problem.aspx?space=1&num=1814)
- [Timus - Crime and Punishment](https://timus.online/problem.aspx?space=1&num=1430)
- [June Challenge 2017 - Euler Sum](https://www.codechef.com/problems/EUSUM)
- [Library Checker - Sum of Floor of Linear](https://judge.yosupo.jp/problem/sum_of_floor_of_linear)
