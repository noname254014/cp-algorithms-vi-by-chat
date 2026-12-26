---
tags:
  - Translated
e_maxx_link: stern_brocot_farey
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/others/stern_brocot_tree_farey_sequences.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Cây Stern-Brocot và các dãy Farey

## Cây Stern-Brocot

Cây Stern-Brocot là một cấu trúc thanh lịch để biểu diễn tập tất cả các phân số dương. Nó được nhà toán học Đức Moritz Stern khám phá độc lập vào năm 1858 và thợ đồng hồ người Pháp Achille Brocot vào năm 1861. Tuy nhiên, một số nguồn quy việc khám phá cho nhà toán học Hy Lạp cổ đại Eratosthenes.

Cấu trúc bắt đầu ở vòng lặp thứ không với hai phân số

$$
    \frac{0}{1}, \frac{1}{0}
$$

trong đó cần lưu ý rằng đại lượng thứ hai không hẳn là một phân số, nhưng nó có thể được diễn giải như một phân số tối giản biểu diễn vô cực.

Ở mỗi vòng lặp tiếp theo, xét tất cả các phân số kề nhau $\frac{a}{b}$ và $\frac{c}{d}$ và chèn [trung bình](https://en.wikipedia.org/wiki/Mediant_(mathematics)) $\frac{a+c}{b+d}$ của chúng vào giữa chúng.

Vài vòng lặp đầu tiên trông như sau:

$$
    \begin{array}{c}
    \dfrac{0}{1}, \dfrac{1}{1}, \dfrac{1}{0} \\
    \dfrac{0}{1}, \dfrac{1}{2}, \dfrac{1}{1}, \dfrac{2}{1}, \dfrac{1}{0} \\
    \dfrac{0}{1}, \dfrac{1}{3}, \dfrac{1}{2}, \dfrac{2}{3}, \dfrac{1}{1}, \dfrac{3}{2}, \dfrac{2}{1}, \dfrac{3}{1}, \dfrac{1}{0}
    \end{array}
$$

Tiếp tục quá trình này đến vô cực sẽ bao phủ *tất cả* các phân số dương. Ngoài ra, tất cả các phân số sẽ *duy nhất* và *tối giản*. Cuối cùng, các phân số cũng sẽ xuất hiện theo thứ tự tăng dần.

Trước khi chứng minh các tính chất này, hãy thực sự cho thấy một hình dung của cây Stern-Brocot, thay vì biểu diễn dạng danh sách. Mỗi phân số trong cây có hai con. Mỗi con là trung bình của tổ tiên gần nhất bên trái và tổ tiên gần nhất bên phải.

<div style="text-align: center;">
  <img src="https://upload.wikimedia.org/wikipedia/commons/3/37/SternBrocotTree.svg" alt="Stern-Brocot tree">
</div>

## Chứng minh

**Thứ tự.** Chứng minh thứ tự là đơn giản. Ta lưu ý rằng trung bình của hai phân số luôn nằm giữa các phân số

$$
    \frac{a}{b} \le \frac{a+c}{b+d} \le \frac{c}{d}
$$

với điều kiện

$$
    \frac{a}{b} \le \frac{c}{d}.
$$

Hai bất đẳng thức có thể dễ dàng được chỉ ra bằng cách viết lại các phân số với mẫu số chung.

Vì thứ tự tăng dần ở vòng lặp thứ không, nó sẽ được duy trì ở mỗi vòng lặp tiếp theo.

**Tính tối giản.** Để chứng minh điều này ta sẽ chỉ ra rằng với bất kỳ hai phân số kề nhau $\frac{a}{b}$ và $\frac{c}{d}$ nào ta có

$$
    bc - ad = 1.
$$

Nhắc lại rằng một phương trình Diophantine với hai biến $ax+by=c$ có nghiệm nếu và chỉ nếu $c$ là bội số của $\gcd(a,b)$. Trong trường hợp của chúng ta điều này ngụ ý rằng $\gcd(a,b) = \gcd(c,d) = 1$, đây là điều ta muốn chỉ ra.

Rõ ràng ở vòng lặp thứ không $bc - ad = 1$. Điều còn lại cần chứng minh là các trung bình giữ tính chất này.

Giả sử hai phân số kề nhau của chúng ta thỏa mãn $bc - ad = 1$, sau khi trung bình được thêm vào danh sách

$$
    \frac{a}{b}, \frac{a+c}{b+d}, \frac{c}{d}
$$

các biểu thức mới trở thành

$$\begin{align}
    b(a+c) - a(b+d) &= 1 \\
    c(b+d) - d(a+c) &= 1
\end{align}$$

mà, dùng $bc-ad=1$, có thể dễ dàng chứng minh là đúng.

Từ điều này ta thấy rằng tính chất luôn được duy trì và do đó tất cả các phân số đều tối giản.

**Sự hiện diện của tất cả các phân số.** Chứng minh này liên quan chặt chẽ đến việc định vị một phân số trong cây Stern-Brocot. Từ tính chất thứ tự ta có rằng cây con bên trái của một phân số chỉ chứa các phân số nhỏ hơn phân số cha, và cây con bên phải chỉ chứa các phân số lớn hơn phân số cha. Điều này nghĩa là ta có thể tìm một phân số bằng cách duyệt cây từ gốc, đi sang trái nếu mục tiêu nhỏ hơn phân số và đi sang phải nếu mục tiêu lớn hơn.

Chọn một phân số mục tiêu dương tùy ý $\frac{x}{y}$. Nó hiển nhiên nằm giữa $\frac{0}{1}$ và $\frac{1}{0}$, nên cách duy nhất để phân số không nằm trong cây là nếu nó cần một số bước vô hạn để đến được nó.

Nếu đúng như vậy, ở tất cả các vòng lặp ta sẽ có

$$
    \frac{a}{b} \lt \frac{x}{y} \lt \frac{c}{d}
$$

mà (dùng sự thật rằng một số nguyên $z \gt 0 \iff z \ge 1$) có thể được viết lại thành

$$
\begin{align}
    bx - ay &\ge 1 \\
    cy - dx &\ge 1.
\end{align}
$$

Bây giờ nhân bất đẳng thức thứ nhất với $c+d$ và bất đẳng thức thứ hai với $a+b$ rồi cộng chúng lại để được

$$
    (c+d)(bx - ay) + (a+b)(cy - dx) \ge a+b+c+d.
$$

Khai triển điều này và dùng tính chất đã chứng minh trước đó $bc-ad=1$ ta được

$$
    x+y \ge a+b+c+d.
$$

Và vì ở mỗi vòng lặp ít nhất một trong $a,b,c,d$ sẽ tăng, quá trình tìm phân số sẽ chứa không quá $x+y$ vòng lặp. Điều này mâu thuẫn với giả định rằng đường đi đến $\frac{x}{y}$ là vô hạn và do đó $\frac{x}{y}$ phải là một phần của cây.

## Thuật toán Xây dựng Cây

Để xây bất kỳ cây con nào của cây Stern-Brocot, chỉ cần biết tổ tiên trái và phải. Ở mức thứ nhất, tổ tiên trái và phải lần lượt là $\frac{0}{1}$ và $\frac{1}{0}$. Dùng chúng, ta tính trung bình và tiến sâu thêm một mức, với trung bình thay thế tổ tiên phải trong cây con bên trái, và ngược lại.

Mã giả này cố xây toàn bộ cây vô hạn:

```cpp
void build(int a = 0, int b = 1, int c = 1, int d = 0, int level = 1) {
    int x = a + c, y = b + d;

    ... output the current fraction x/y at the current level in the tree
    
    build(a, b, x, y, level + 1);
    build(x, y, c, d, level + 1);
}
```

## Thuật toán Tìm Phân số

Thuật toán tìm kiếm đã được mô tả trong chứng minh rằng tất cả các phân số xuất hiện trong cây, nhưng ta sẽ lặp lại nó ở đây. Thuật toán là một thuật toán tìm kiếm nhị phân. Ban đầu ta đứng ở gốc của cây và so sánh mục tiêu của ta với phân số hiện tại. Nếu chúng giống nhau ta xong và dừng quá trình. Nếu mục tiêu của ta nhỏ hơn ta di chuyển đến con bên trái, nếu không ta di chuyển đến con bên phải.

### Tìm kiếm ngây thơ

Dưới đây là một cài đặt trả về đường đi đến một phân số cho trước $\frac{p}{q}$ dưới dạng một dãy các ký tự $'L'$ và $'R'$, nghĩa là duyệt đến con bên trái và bên phải tương ứng. Dãy ký tự này định nghĩa duy nhất tất cả các phân số dương và được gọi là hệ số Stern-Brocot.

```cpp
string find(int p, int q) {
    int pL = 0, qL = 1;
    int pR = 1, qR = 0;
    int pM = 1, qM = 1;
    string res;
    while(pM != p || qM != q) {
        if(p * qM < pM * q) {
            res += 'L';
            tie(pR, qR) = {pM, qM};
        } else {
            res += 'R';
            tie(pL, qL) = {pM, qM};
        }
        tie(pM, qM) = pair{pL + pR, qL + qR};
    }
    return res;
}
```

Các số vô tỉ trong hệ số Stern-Brocot tương ứng với các dãy ký tự vô hạn. Dọc theo đường đi vô tận hướng tới số vô tỉ, thuật toán sẽ tìm các phân số tối giản với mẫu số tăng dần dần cung cấp các xấp xỉ ngày càng tốt hơn của số vô tỉ. Vì vậy bằng cách lấy một tiền tố của dãy vô hạn, các xấp xỉ với độ chính xác mong muốn bất kỳ có thể đạt được. Ứng dụng này quan trọng trong chế tạo đồng hồ, điều này giải thích tại sao cây được khám phá trong lĩnh vực đó.

Lưu ý rằng với một phân số $\frac{p}{q}$, độ dài của dãy kết quả có thể lớn đến $O(p+q)$, ví dụ khi phân số có dạng $\frac{p}{1}$. Điều này nghĩa là thuật toán ở trên **không nên được dùng, trừ khi đây là độ phức tạp chấp nhận được**!

### Tìm kiếm logarit

May mắn thay, có thể nâng cấp thuật toán ở trên để đảm bảo độ phức tạp $O(\log (p+q))$. Cho việc này ta nên lưu ý rằng nếu các phân số biên hiện tại là $\frac{p_L}{q_L}$ và $\frac{p_R}{q_R}$, thì bằng cách thực hiện $a$ bước sang phải ta di chuyển đến phân số $\frac{p_L + a p_R}{q_L + a q_R}$, và bằng cách thực hiện $a$ bước sang trái, ta di chuyển đến phân số $\frac{a p_L + p_R}{a q_L + q_R}$.

Vì vậy, thay vì thực hiện các bước $L$ hoặc $R$ từng cái một, ta có thể thực hiện $k$ bước theo cùng một hướng một lúc, sau đó ta sẽ chuyển sang đi theo hướng khác, v.v. Bằng cách này, ta có thể tìm đường đi đến phân số $\frac{p}{q}$ dưới dạng mã hóa độ dài chạy của nó.

Vì các hướng xen kẽ theo cách này, ta sẽ luôn biết chọn hướng nào. Vì vậy, để tiện ta có thể biểu diễn đường đi đến một phân số $\frac{p}{q}$ dưới dạng một dãy các phân số

$$
\frac{p_0}{q_0}, \frac{p_1}{q_1}, \frac{p_2}{q_2}, \dots, \frac{p_n}{q_n}, \frac{p_{n+1}}{q_{n+1}} = \frac{p}{q}
$$

sao cho $\frac{p_{k-1}}{q_{k-1}}$ và $\frac{p_k}{q_k}$ là các biên của khoảng tìm kiếm ở bước thứ $k$, bắt đầu với $\frac{p_0}{q_0} = \frac{0}{1}$ và $\frac{p_1}{q_1} = \frac{1}{0}$. Sau đó, sau bước thứ $k$ ta di chuyển đến một phân số

$$
\frac{p_{k+1}}{q_{k+1}} = \frac{p_{k-1} + a_k p_k}{q_{k-1} + a_k q_k},
$$

trong đó $a_k$ là một số nguyên dương. Nếu bạn quen thuộc với [các phân số liên tục](../algebra/continued-fractions.md), bạn sẽ nhận ra rằng dãy $\frac{p_i}{q_i}$ là dãy các phân số hội tụ của $\frac{p}{q}$ và dãy $[a_1; a_2, \dots, a_{n}, 1]$ biểu diễn phân số liên tục của $\frac{p}{q}$.

Điều này cho phép tìm mã hóa độ dài chạy của đường đi đến $\frac{p}{q}$ theo cách đi theo thuật toán tính biểu diễn phân số liên tục của phân số $\frac{p}{q}$:

```cpp
auto find(int p, int q) {
    bool right = true;
    vector<pair<int, char>> res;
    while(q) {
        res.emplace_back(p / q, right ? 'R' : 'L');
        tie(p, q) = pair{q, p % q};
        right ^= 1;
    }
    res.back().first--;
    return res;
}
```

Tuy nhiên, cách tiếp cận này chỉ hoạt động nguyên trạng nếu ta đã biết $\frac{p}{q}$ và muốn tìm vị trí của nó trong cây Stern-Brocot.

Trong thực tế, thường xuyên xảy ra trường hợp $\frac{p}{q}$ không được biết trước, nhưng ta có thể kiểm tra với một $\frac{x}{y}$ cụ thể xem $\frac{x}{y} < \frac{p}{q}$ hay không.

Biết điều này, ta có thể mô phỏng phép tìm kiếm trên cây Stern-Brocot bằng cách duy trì các biên hiện tại $\frac{p_{k-1}}{q_{k-1}}$ và $\frac{p_k}{q_k}$, và tìm mỗi $a_k$ bằng tìm kiếm nhị phân. Thuật toán sau đó hơi kỹ thuật hơn, nhưng nó vẫn được đảm bảo có độ phức tạp $O(\log (p+q))$. Điều này không thể được cải thiện nói chung, vì riêng số số hạng đã là $\Theta(\log (p+q))$ trong trường hợp xấu nhất.

Để đạt cận này, mỗi $a_k$ phải được tìm bằng cách trước tiên nhân đôi một giá trị ứng viên cho đến khi nó vượt quá, và chỉ sau đó tìm kiếm nhị phân trong khoảng cuối cùng. Điều này tốn $O(\log a_k)$ phép so sánh. Tìm kiếm nhị phân mỗi $a_k$ trên một khoảng cố định thay vào đó sẽ tốn $O(\log (p+q))$ cho mỗi số hạng, dẫn đến cận yếu hơn $O(\log^2 (p+q))$ tổng thể.

Tổng sau đó là $O\left(\sum_k \left(1 + \log a_k\right)\right)$, và cả hai phần đều là $O(\log (p+q))$. Số số hạng là $O(\log (p+q))$, vì $p_k$ và $q_k$ tăng ít nhất nhanh như các số Fibonacci, đó là tăng trưởng chậm nhất, đạt được khi mỗi $a_k$ bằng 1. Và cộng hai truy hồi trên cho $p_{k+1} + q_{k+1} = (p_{k-1} + q_{k-1}) + a_k (p_k + q_k) \geq a_k (p_k + q_k)$, nên $p + q \geq \prod_k a_k$ và do đó $\sum_k \log a_k \leq \log (p+q)$.

## Dãy Farey

Dãy Farey bậc $n$ là dãy được sắp xếp các phân số giữa 0 và 1 có mẫu số không vượt quá $n$.

Các dãy được đặt tên theo nhà địa chất người Anh John Farey, người vào năm 1816 đã phỏng đoán rằng bất kỳ phân số nào trong dãy Farey là trung bình của các láng giềng của nó. Điều này được chứng minh một thời gian sau bởi Cauchy, nhưng độc lập với cả hai người, nhà toán học Haros đã đi đến gần như cùng kết luận vào năm 1802.

Các dãy Farey có nhiều tính chất thú vị riêng, nhưng mối liên hệ với cây Stern-Brocot là rõ ràng nhất. Thực tế, các dãy Farey có thể được thu bằng cách cắt tỉa các nhánh khỏi cây.

Từ thuật toán xây dựng cây Stern-Brocot, ta thu được một thuật toán cho các dãy Farey. Bắt đầu với danh sách các phân số $\frac{0}{1}, \frac{1}{0}$. Ở mỗi vòng lặp tiếp theo, chỉ chèn trung bình nếu mẫu số không vượt quá $n$. Ở một điểm nào đó danh sách sẽ ngừng thay đổi và dãy Farey mong muốn sẽ được tìm.

### Độ dài của một Dãy Farey

Một dãy Farey bậc $n$ chứa tất cả các phần tử của dãy Farey bậc $n-1$ cũng như tất cả các phân số tối giản có mẫu số $n$, nhưng cái sau chỉ là hàm phi $\varphi(n)$. Vậy độ dài $L_n$ của dãy Farey bậc $n$ là

$$
    L_n = L_{n-1} + \varphi(n)
$$

hoặc tương đương, bằng cách giải truy hồi ta được

$$
    L_n = 1 + \sum_{k=1}^n \varphi(k).
$$
