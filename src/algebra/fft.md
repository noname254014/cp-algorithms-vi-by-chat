---
tags:
  - Translated
e_maxx_link: fft_multiply
---

# Biến đổi Fourier nhanh { #fast-fourier-transform }

Trong bài viết này ta sẽ thảo luận một thuật toán cho phép nhân hai đa thức độ dài $n$ trong thời gian $O(n \log n)$, tốt hơn so với phép nhân trực tiếp mất $O(n^2)$.
Rõ ràng việc nhân hai số lớn cũng có thể quy về nhân đa thức, nên hai số lớn cũng có thể được nhân trong $O(n \log n)$ (với $n$ là số chữ số của các số đó).

Việc phát hiện **biến đổi Fourier nhanh (FFT)** được cho là của Cooley và Tukey, những người đã công bố thuật toán năm 1965.
Nhưng thực tế FFT đã được phát hiện nhiều lần trước đó, chỉ là tầm quan trọng của nó chưa được hiểu rõ trước khi máy tính hiện đại ra đời.
Một số nhà nghiên cứu cho rằng việc phát hiện FFT thuộc về Runge và König năm 1924.
Nhưng thực ra Gauss đã phát triển phương pháp như vậy từ năm 1805, chỉ là không công bố.

Lưu ý rằng thuật toán FFT trình bày ở đây chạy trong $O(n \log n)$, nhưng nó không hoạt động để nhân các đa thức lớn tùy ý với hệ số lớn tùy ý hay nhân các số nguyên lớn tùy ý.
Nó có thể dễ dàng xử lý đa thức kích thước $10^5$ với hệ số nhỏ, hoặc nhân hai số kích thước $10^6$, thường là đủ cho các bài toán lập trình thi đấu. Vượt quá quy mô nhân các số với $10^6$ bit, phạm vi và độ chính xác của số dấu phẩy động dùng trong tính toán sẽ không đủ để cho kết quả cuối chính xác, mặc dù có các biến thể phức tạp hơn có thể thực hiện nhân đa thức/số nguyên lớn tùy ý.
Ví dụ năm 1971 Schönhage và Strassen đã phát triển một biến thể để nhân các số lớn tùy ý áp dụng FFT đệ quy trong các cấu trúc vành, chạy trong $O(n \log n \log \log n)$.
Và gần đây (năm 2019) Harvey và van der Hoeven đã công bố một thuật toán chạy trong $O(n \log n)$ thực sự.

## Biến đổi Fourier rời rạc { #discrete-fourier-transform }

Giả sử có một đa thức bậc $n - 1$:

$$A(x) = a_0 x^0 + a_1 x^1 + \dots + a_{n-1} x^{n-1}$$

Không mất tính tổng quát ta giả sử $n$ — số hệ số — là lũy thừa của 2.
Nếu $n$ không phải lũy thừa của 2, ta chỉ cần thêm các hạng tử thiếu $a_i x^i$ và đặt các hệ số $a_i$ bằng $0$.

Lý thuyết số phức cho ta biết phương trình $x^n = 1$ có $n$ nghiệm phức (gọi là căn đơn vị thứ $n$), và các nghiệm có dạng $w_{n, k} = e^{\frac{2 k \pi i}{n}}$ với $k = 0 \dots n-1$.
Ngoài ra các số phức này có một số tính chất rất thú vị:
ví dụ căn đơn vị chính thứ $n$ $w_n = w_{n, 1} = e^{\frac{2 \pi i}{n}}$ có thể dùng để mô tả tất cả các căn đơn vị thứ $n$ khác: $w_{n, k} = (w_n)^k$.

**Biến đổi Fourier rời rạc (DFT)** của đa thức $A(x)$ (hay tương đương của vectơ hệ số $(a_0, a_1, \dots, a_{n-1})$) được định nghĩa là các giá trị của đa thức tại các điểm $x = w_{n, k}$, tức là vectơ:

$$\begin{align}
\text{DFT}(a_0, a_1, \dots, a_{n-1}) &= (y_0, y_1, \dots, y_{n-1}) \\
&= (A(w_{n, 0}), A(w_{n, 1}), \dots, A(w_{n, n-1})) \\
&= (A(w_n^0), A(w_n^1), \dots, A(w_n^{n-1}))
\end{align}$$

Tương tự **biến đổi Fourier rời rạc ngược** được định nghĩa:
DFT ngược của các giá trị đa thức $(y_0, y_1, \dots, y_{n-1})$ là các hệ số của đa thức $(a_0, a_1, \dots, a_{n-1})$.

$$\text{InverseDFT}(y_0, y_1, \dots, y_{n-1}) = (a_0, a_1, \dots, a_{n-1})$$

Như vậy, nếu DFT thuận tính các giá trị của đa thức tại các căn đơn vị thứ $n$, thì DFT ngược có thể khôi phục các hệ số của đa thức từ những giá trị đó.

### Ứng dụng của DFT: nhân nhanh các đa thức { #application-of-the-dft-fast-multiplication-of-polynomials }

Bây giờ ta xét hai đa thức $A$ và $B$.
Ta tính DFT cho mỗi đa thức: $\text{DFT}(A)$ và $\text{DFT}(B)$.

Điều gì xảy ra nếu ta nhân các đa thức này?
Rõ ràng tại mỗi điểm các giá trị chỉ đơn giản được nhân với nhau, tức là

$$(A \cdot B)(x) = A(x) \cdot B(x).$$

Điều này có nghĩa nếu ta nhân các vectơ $\text{DFT}(A)$ và $\text{DFT}(B)$ — bằng cách nhân từng phần tử của một vectơ với phần tử tương ứng của vectơ kia — thì ta nhận được chính DFT của đa thức $\text{DFT}(A \cdot B)$:

$$\text{DFT}(A \cdot B) = \text{DFT}(A) \cdot \text{DFT}(B)$$

Cuối cùng, áp dụng DFT ngược, ta thu được:

$$A \cdot B = \text{InverseDFT}(\text{DFT}(A) \cdot \text{DFT}(B))$$

Ở vế phải, tích của hai DFT nghĩa là tích từng cặp của các phần tử vectơ.
Việc này có thể tính trong $O(n)$.
Nếu ta có thể tính DFT và DFT ngược trong $O(n \log n)$, thì ta có thể tính tích của hai đa thức (và do đó cả hai số lớn) với cùng độ phức tạp thời gian.

Cần lưu ý rằng hai đa thức phải có cùng bậc.
Nếu không, hai vectơ kết quả của DFT sẽ có độ dài khác nhau.
Ta có thể làm được điều này bằng cách thêm các hệ số có giá trị $0$.

Và cũng vì kết quả tích của hai đa thức là một đa thức bậc $2(n - 1)$, ta phải nhân đôi bậc của mỗi đa thức (lại bằng cách đệm $0$).
Từ một vectơ với $n$ giá trị ta không thể khôi phục đa thức mong muốn với $2n - 1$ hệ số.

### Biến đổi Fourier nhanh { #fast-fourier-transform_1 }

**Biến đổi Fourier nhanh** là phương pháp cho phép tính DFT trong $O(n \log n)$.
Ý tưởng cơ bản của FFT là áp dụng chia để trị.
Ta chia vectơ hệ số của đa thức thành hai vectơ, tính đệ quy DFT cho mỗi vectơ, rồi kết hợp kết quả để tính DFT của toàn bộ đa thức.

Giả sử có đa thức $A(x)$ bậc $n - 1$, với $n$ là lũy thừa của 2 và $n > 1$:

$$A(x) = a_0 x^0 + a_1 x^1 + \dots + a_{n-1} x^{n-1}$$

Ta chia thành hai đa thức nhỏ hơn, một chỉ chứa các hệ số ở vị trí chẵn, một chứa các hệ số ở vị trí lẻ:

$$\begin{align}
A_0(x) &= a_0 x^0 + a_2 x^1 + \dots + a_{n-2} x^{\frac{n}{2}-1} \\
A_1(x) &= a_1 x^0 + a_3 x^1 + \dots + a_{n-1} x^{\frac{n}{2}-1}
\end{align}$$

Dễ thấy rằng

$$A(x) = A_0(x^2) + x A_1(x^2).$$

Các đa thức $A_0$ và $A_1$ chỉ có một nửa số hệ số so với đa thức $A$.
Nếu ta có thể tính $\text{DFT}(A)$ trong thời gian tuyến tính từ $\text{DFT}(A_0)$ và $\text{DFT}(A_1)$, thì ta có công thức đệ quy $T_{\text{DFT}}(n) = 2 T_{\text{DFT}}\left(\frac{n}{2}\right) + O(n)$ cho độ phức tạp thời gian, dẫn đến $T_{\text{DFT}}(n) = O(n \log n)$ theo **định lý master**.

Hãy xem cách thực hiện điều đó.

Giả sử ta đã tính các vectơ $\left(y_k^0\right)_{k=0}^{n/2-1} = \text{DFT}(A_0)$ và $\left(y_k^1\right)_{k=0}^{n/2-1} = \text{DFT}(A_1)$.
Hãy tìm biểu thức cho $\left(y_k\right)_{k=0}^{n-1} = \text{DFT}(A)$.

Đối với $\frac{n}{2}$ giá trị đầu, ta chỉ cần dùng phương trình đã ghi chú $A(x) = A_0(x^2) + x A_1(x^2)$:

$$y_k = y_k^0 + w_n^k y_k^1, \quad k = 0 \dots \frac{n}{2} - 1.$$

Tuy nhiên đối với $\frac{n}{2}$ giá trị sau, ta cần tìm một biểu thức hơi khác:

$$\begin{align}
y_{k+n/2} &= A\left(w_n^{k+n/2}\right) \\
&= A_0\left(w_n^{2k+n}\right) + w_n^{k + n/2} A_1\left(w_n^{2k+n}\right) \\
&= A_0\left(w_n^{2k} w_n^n\right) + w_n^k w_n^{n/2} A_1\left(w_n^{2k} w_n^n\right) \\
&= A_0\left(w_n^{2k}\right) - w_n^k A_1\left(w_n^{2k}\right) \\
&= y_k^0 - w_n^k y_k^1
\end{align}$$

Ở đây ta lại dùng $A(x) = A_0(x^2) + x A_1(x^2)$ và hai đồng nhất thức $w_n^n = 1$ và $w_n^{n/2} = -1$.

Do đó ta có các công thức mong muốn để tính toàn bộ vectơ $(y_k)$:

$$\begin{align}
y_k &= y_k^0 + w_n^k y_k^1, &\quad k = 0 \dots \frac{n}{2} - 1, \\
y_{k+n/2} &= y_k^0 - w_n^k y_k^1, &\quad k = 0 \dots \frac{n}{2} - 1.
\end{align}$$

(Mẫu $a + b$ và $a - b$ này đôi khi được gọi là **bướm** (butterfly).)

Như vậy ta đã biết cách tính DFT trong $O(n \log n)$.

### FFT ngược { #inverse-fft }

Giả sử cho vectơ $(y_0, y_1, \dots y_{n-1})$ — các giá trị của đa thức $A$ bậc $n - 1$ tại các điểm $x = w_n^k$.
Ta muốn khôi phục các hệ số $(a_0, a_1, \dots, a_{n-1})$ của đa thức.
Bài toán đã biết này gọi là **nội suy**, và có các thuật toán tổng quát để giải.
Nhưng trong trường hợp đặc biệt này (vì ta biết các giá trị tại các căn đơn vị), ta có thể có một thuật toán đơn giản hơn nhiều (thực chất giống với FFT thuận).

Ta có thể viết DFT, theo định nghĩa, dưới dạng ma trận:

$$
\begin{pmatrix}
w_n^0 & w_n^0 & w_n^0 & w_n^0 & \cdots & w_n^0 \\
w_n^0 & w_n^1 & w_n^2 & w_n^3 & \cdots & w_n^{n-1} \\
w_n^0 & w_n^2 & w_n^4 & w_n^6 & \cdots & w_n^{2(n-1)} \\
w_n^0 & w_n^3 & w_n^6 & w_n^9 & \cdots & w_n^{3(n-1)} \\
\vdots & \vdots & \vdots & \vdots & \ddots & \vdots \\
w_n^0 & w_n^{n-1} & w_n^{2(n-1)} & w_n^{3(n-1)} & \cdots & w_n^{(n-1)(n-1)}
\end{pmatrix} \begin{pmatrix}
a_0 \\ a_1 \\ a_2 \\ a_3 \\ \vdots \\ a_{n-1}
\end{pmatrix} = \begin{pmatrix}
y_0 \\ y_1 \\ y_2 \\ y_3 \\ \vdots \\ y_{n-1}
\end{pmatrix}
$$

Ma trận này gọi là **ma trận Vandermonde**.

Như vậy ta có thể tính vectơ $(a_0, a_1, \dots, a_{n-1})$ bằng cách nhân vectơ $(y_0, y_1, \dots y_{n-1})$ từ bên trái với nghịch đảo của ma trận:

$$
\begin{pmatrix}
a_0 \\ a_1 \\ a_2 \\ a_3 \\ \vdots \\ a_{n-1}
\end{pmatrix} = \begin{pmatrix}
w_n^0 & w_n^0 & w_n^0 & w_n^0 & \cdots & w_n^0 \\
w_n^0 & w_n^1 & w_n^2 & w_n^3 & \cdots & w_n^{n-1} \\
w_n^0 & w_n^2 & w_n^4 & w_n^6 & \cdots & w_n^{2(n-1)} \\
w_n^0 & w_n^3 & w_n^6 & w_n^9 & \cdots & w_n^{3(n-1)} \\
\vdots & \vdots & \vdots & \vdots & \ddots & \vdots \\
w_n^0 & w_n^{n-1} & w_n^{2(n-1)} & w_n^{3(n-1)} & \cdots & w_n^{(n-1)(n-1)}
\end{pmatrix}^{-1} \begin{pmatrix}
y_0 \\ y_1 \\ y_2 \\ y_3 \\ \vdots \\ y_{n-1}
\end{pmatrix}
$$

Một kiểm tra nhanh có thể xác minh rằng nghịch đảo của ma trận có dạng sau:

$$
\frac{1}{n}
\begin{pmatrix}
w_n^0 & w_n^0 & w_n^0 & w_n^0 & \cdots & w_n^0 \\
w_n^0 & w_n^{-1} & w_n^{-2} & w_n^{-3} & \cdots & w_n^{-(n-1)} \\
w_n^0 & w_n^{-2} & w_n^{-4} & w_n^{-6} & \cdots & w_n^{-2(n-1)} \\
w_n^0 & w_n^{-3} & w_n^{-6} & w_n^{-9} & \cdots & w_n^{-3(n-1)} \\
\vdots & \vdots & \vdots & \vdots & \ddots & \vdots \\
w_n^0 & w_n^{-(n-1)} & w_n^{-2(n-1)} & w_n^{-3(n-1)} & \cdots & w_n^{-(n-1)(n-1)}
\end{pmatrix}
$$

Như vậy ta có công thức:

$$a_k = \frac{1}{n} \sum_{j=0}^{n-1} y_j w_n^{-k j}$$

So sánh với công thức cho $y_k$

$$y_k = \sum_{j=0}^{n-1} a_j w_n^{k j},$$

ta nhận thấy các bài toán này gần như giống nhau, nên các hệ số $a_k$ có thể tìm bằng cùng thuật toán chia để trị, cũng như FFT thuận, chỉ cần thay $w_n^k$ bằng $w_n^{-k}$, và cuối cùng chia các hệ số kết quả cho $n$.

Như vậy việc tính DFT ngược gần như giống với tính DFT thuận, và cũng có thể thực hiện trong $O(n \log n)$.

### Cài đặt { #implementation }

Ở đây ta trình bày một **cài đặt FFT** đệ quy đơn giản và FFT ngược, cả hai trong một hàm, vì sự khác biệt giữa FFT thuận và ngược rất nhỏ.
Để lưu số phức ta dùng kiểu complex trong STL của C++.

```{.cpp file=fft_recursive}
using cd = complex<double>;
const double PI = acos(-1);

void fft(vector<cd> & a, bool invert) {
    int n = a.size();
    if (n == 1)
        return;

    vector<cd> a0(n / 2), a1(n / 2);
    for (int i = 0; 2 * i < n; i++) {
        a0[i] = a[2*i];
        a1[i] = a[2*i+1];
    }
    fft(a0, invert);
    fft(a1, invert);

    double ang = 2 * PI / n * (invert ? -1 : 1);
    cd w(1), wn(cos(ang), sin(ang));
    for (int i = 0; 2 * i < n; i++) {
        a[i] = a0[i] + w * a1[i];
        a[i + n/2] = a0[i] - w * a1[i];
        if (invert) {
            a[i] /= 2;
            a[i + n/2] /= 2;
        }
        w *= wn;
    }
}
```

Hàm nhận một vectơ hệ số, và sẽ tính DFT hoặc DFT ngược rồi lưu kết quả lại vào chính vectơ này.
Đối số $\text{invert}$ cho biết nên tính DFT thuận hay ngược.
Trong hàm ta trước hết kiểm tra nếu độ dài vectơ bằng một, nếu vậy thì không cần làm gì.
Nếu không ta chia vectơ $a$ thành hai vectơ $a0$ và $a1$ rồi tính DFT cho cả hai đệ quy.
Sau đó ta khởi tạo giá trị $wn$ và biến $w$, sẽ chứa lũy thừa hiện tại của $wn$.
Rồi các giá trị của DFT kết quả được tính bằng các công thức trên.

Nếu cờ $\text{invert}$ được bật, ta thay $wn$ bằng $wn^{-1}$, và mỗi giá trị kết quả được chia cho $2$ (vì việc này được làm ở mỗi mức đệ quy, cuối cùng sẽ chia các giá trị cuối cho $n$).

Dùng hàm này ta có thể tạo hàm để **nhân hai đa thức**:

```{.cpp file=fft_multiply}
vector<int> multiply(vector<int> const& a, vector<int> const& b) {
    vector<cd> fa(a.begin(), a.end()), fb(b.begin(), b.end());
    int n = 1;
    while (n < a.size() + b.size()) 
        n <<= 1;
    fa.resize(n);
    fb.resize(n);

    fft(fa, false);
    fft(fb, false);
    for (int i = 0; i < n; i++)
        fa[i] *= fb[i];
    fft(fa, true);

    vector<int> result(n);
    for (int i = 0; i < n; i++)
        result[i] = round(fa[i].real());
    return result;
}
```

Hàm này làm việc với đa thức hệ số nguyên, nhưng bạn cũng có thể điều chỉnh để làm việc với các kiểu khác.
Vì có một số sai số khi làm việc với số phức, ta cần làm tròn các hệ số kết quả ở cuối.

Cuối cùng hàm để **nhân** hai số lớn thực tế không khác hàm nhân đa thức.
Điều duy nhất ta phải làm sau đó là chuẩn hóa số:

```cpp
    int carry = 0;
    for (int i = 0; i < n; i++)
        result[i] += carry;
        carry = result[i] / 10;
        result[i] %= 10;
    }
```

<!-- vi:them -->
> **Ghi chú của người dịch:** Đoạn code trên thiếu dấu `{` sau vòng `for` (lỗi của bản gốc). Đúng ra là `for (int i = 0; i < n; i++) {`.
<!-- /vi:them -->

Vì độ dài tích của hai số không bao giờ vượt quá tổng độ dài cả hai số, kích thước vectơ đủ để thực hiện tất cả các phép nhớ.

### Cải tiến cài đặt: tính toán tại chỗ { #improved-implementation-in-place-computation }

Để tăng hiệu quả, ta sẽ chuyển từ cài đặt đệ quy sang cài đặt lặp.
Trong cài đặt đệ quy ở trên, ta tách rõ ràng vectơ $a$ thành hai vectơ: các phần tử ở vị trí chẵn được gán cho một vectơ tạm, còn các phần tử ở vị trí lẻ được gán cho vectơ kia.
Tuy nhiên, nếu ta sắp xếp lại các phần tử theo một cách nhất định thì không cần tạo các vectơ tạm này (tức là mọi phép tính có thể làm "tại chỗ", ngay trong vectơ $A$).

Lưu ý rằng ở mức đệ quy đầu tiên, các phần tử mà bit thấp nhất của vị trí bằng 0 được gán cho vectơ $a_0$, còn các phần tử có bit thấp nhất bằng 1 được gán cho $a_1$.
Ở mức đệ quy thứ hai cũng xảy ra điều tương tự, nhưng với bit thấp thứ hai, v.v.
Do đó, nếu ta đảo ngược các bit của vị trí mỗi hệ số rồi sắp xếp theo các giá trị đảo ngược này, ta sẽ được thứ tự mong muốn (gọi là hoán vị đảo bit).

Ví dụ, thứ tự mong muốn với $n = 8$ có dạng:

$$a = \bigg\{ \Big[ (a_0, a_4), (a_2, a_6) \Big], \Big[ (a_1, a_5), (a_3, a_7) \Big] \bigg\}$$

Thật vậy, ở mức đệ quy đầu tiên (phần được bao bởi dấu ngoặc nhọn), vectơ được chia thành hai phần $[a_0, a_2, a_4, a_6]$ và $[a_1, a_3, a_5, a_7]$.
Như ta thấy, trong hoán vị đảo bit, điều này ứng với việc đơn giản là chia đôi vectơ: $\frac{n}{2}$ phần tử đầu và $\frac{n}{2}$ phần tử cuối.
Sau đó mỗi nửa được gọi đệ quy.
Giả sử DFT thu được của mỗi nửa được trả về ngay tại chỗ của chính các phần tử đó (tức là tương ứng ở nửa đầu và nửa sau của vectơ $a$).

$$a = \bigg\{ \Big[y_0^0, y_1^0, y_2^0, y_3^0\Big], \Big[y_0^1, y_1^1, y_2^1, y_3^1 \Big] \bigg\}$$

Bây giờ ta muốn gộp hai DFT thành một DFT cho cả vectơ.
Thứ tự các phần tử đã lý tưởng, và ta cũng có thể thực hiện phép gộp trực tiếp ngay trong vectơ này.
Ta có thể lấy các phần tử $y_0^0$ và $y_0^1$ rồi thực hiện phép biến đổi bướm (butterfly transform).
Vị trí của hai giá trị thu được trùng với vị trí của hai giá trị ban đầu, nên ta được:

$$a = \bigg\{ \Big[y_0^0 + w_n^0 y_0^1, y_1^0, y_2^0, y_3^0\Big], \Big[y_0^0 - w_n^0 y_0^1, y_1^1, y_2^1, y_3^1\Big] \bigg\}$$

Tương tự, ta có thể tính phép biến đổi bướm của $y_1^0$ và $y_1^1$ rồi đặt kết quả vào đúng chỗ của chúng, và cứ tiếp tục như vậy.
Kết quả là:

$$a = \bigg\{ \Big[y_0^0 + w_n^0 y_0^1, y_1^0 + w_n^1 y_1^1, y_2^0 + w_n^2 y_2^1, y_3^0 + w_n^3 y_3^1\Big], \Big[y_0^0 - w_n^0 y_0^1, y_1^0 - w_n^1 y_1^1, y_2^0 - w_n^2 y_2^1, y_3^0 - w_n^3 y_3^1\Big] \bigg\}$$

Như vậy ta đã tính được DFT cần tìm từ vectơ $a$.

Ở đây ta mới mô tả quá trình tính DFT ở mức đệ quy đầu tiên, nhưng hiển nhiên cách làm này cũng đúng cho mọi mức khác.
Vì vậy, sau khi áp dụng hoán vị đảo bit, ta có thể tính DFT tại chỗ mà không cần thêm bộ nhớ.

Điều này còn cho phép ta bỏ luôn đệ quy.
Ta chỉ cần bắt đầu từ mức thấp nhất, tức là chia vectơ thành các cặp và áp dụng phép biến đổi bướm cho chúng.
Kết quả là vectơ $a$ đã được thực hiện xong công việc của mức cuối cùng.
Ở bước tiếp theo, ta chia vectơ thành các vectơ con kích thước $4$ và lại áp dụng phép biến đổi bướm, thu được DFT của mỗi khối kích thước $4$.
Và cứ tiếp tục như vậy.
Cuối cùng, ở bước cuối ta đã có kết quả DFT của cả hai nửa của $a$, và áp dụng phép biến đổi bướm ta được DFT của cả vectơ $a$.

```{.cpp file=fft_implementation_iterative}
using cd = complex<double>;
const double PI = acos(-1);

int reverse(int num, int lg_n) {
    int res = 0;
    for (int i = 0; i < lg_n; i++) {
        if (num & (1 << i))
            res |= 1 << (lg_n - 1 - i);
    }
    return res;
}

void fft(vector<cd> & a, bool invert) {
    int n = a.size();
    int lg_n = 0;
    while ((1 << lg_n) < n)
        lg_n++;

    for (int i = 0; i < n; i++) {
        if (i < reverse(i, lg_n))
            swap(a[i], a[reverse(i, lg_n)]);
    }

    for (int len = 2; len <= n; len <<= 1) {
        double ang = 2 * PI / len * (invert ? -1 : 1);
        cd wlen(cos(ang), sin(ang));
        for (int i = 0; i < n; i += len) {
            cd w(1);
            for (int j = 0; j < len / 2; j++) {
                cd u = a[i+j], v = a[i+j+len/2] * w;
                a[i+j] = u + v;
                a[i+j+len/2] = u - v;
                w *= wlen;
            }
        }
    }

    if (invert) {
        for (cd & x : a)
            x /= n;
    }
}
```

Đầu tiên, ta áp dụng hoán vị đảo bit bằng cách hoán đổi mỗi phần tử với phần tử ở vị trí đảo ngược.
Sau đó, qua $\log n - 1$ giai đoạn của thuật toán, ta tính DFT cho mỗi khối có kích thước $\text{len}$ tương ứng.
Tất cả các khối đó dùng chung một căn đơn vị $\text{wlen}$.
Ta duyệt qua mọi khối và thực hiện phép biến đổi bướm trên từng khối.

<!-- vi:them -->
> **Ghi chú của người dịch:** Số giai đoạn đúng là $\log_2 n$ (không phải $\log n - 1$): vòng lặp chạy với $\text{len} = 2, 4, \dots, n$, ví dụ $n = 8$ có 3 giai đoạn. Đây là lỗi của bản gốc.
<!-- /vi:them -->

Ta có thể tối ưu thêm việc đảo bit.
Trong cài đặt trước, ta duyệt qua mọi bit của chỉ số để tạo chỉ số đã đảo bit.
Tuy nhiên, ta có thể đảo bit theo một cách khác.

Giả sử $j$ đang chứa giá trị đảo bit của $i$.
Khi đó, để chuyển sang $i + 1$, ta phải tăng $i$ và cũng phải tăng $j$, nhưng trong một hệ đếm "đảo ngược".
Cộng thêm một trong hệ nhị phân thông thường tương đương với việc lật mọi số 1 ở cuối thành 0, rồi lật số 0 đứng ngay trước chúng thành 1.
Tương tự, trong hệ đếm "đảo ngược", ta lật tất cả các số 1 ở đầu, và lật cả số 0 tiếp theo.

Như vậy ta có cài đặt sau:

```{.cpp file=fft_implementation_iterative_opt}
using cd = complex<double>;
const double PI = acos(-1);

void fft(vector<cd> & a, bool invert) {
    int n = a.size();

    for (int i = 1, j = 0; i < n; i++) {
        int bit = n >> 1;
        for (; j & bit; bit >>= 1)
            j ^= bit;
        j ^= bit;

        if (i < j)
            swap(a[i], a[j]);
    }

    for (int len = 2; len <= n; len <<= 1) {
        double ang = 2 * PI / len * (invert ? -1 : 1);
        cd wlen(cos(ang), sin(ang));
        for (int i = 0; i < n; i += len) {
            cd w(1);
            for (int j = 0; j < len / 2; j++) {
                cd u = a[i+j], v = a[i+j+len/2] * w;
                a[i+j] = u + v;
                a[i+j+len/2] = u - v;
                w *= wlen;
            }
        }
    }

    if (invert) {
        for (cd & x : a)
            x /= n;
    }
}
```

Ngoài ra, ta có thể tính trước hoán vị đảo bit.
Điều này đặc biệt hữu ích khi kích thước $n$ giống nhau ở mọi lần gọi.
Thậm chí khi chỉ có ba lần gọi (là số lần cần để nhân hai đa thức), hiệu quả đã thấy rõ.
Ta cũng có thể tính trước mọi căn đơn vị và các lũy thừa của chúng.


## Biến đổi lý thuyết số { #number-theoretic-transform }

Bây giờ ta thay đổi mục tiêu một chút.
Ta vẫn muốn nhân hai đa thức trong $O(n \log n)$, nhưng lần này muốn tính các hệ số modulo một số nguyên tố $p$.
Tất nhiên với nhiệm vụ này ta có thể dùng DFT thông thường và áp dụng toán tử modulo lên kết quả.
Tuy nhiên làm vậy có thể dẫn đến sai số làm tròn, đặc biệt khi xử lý số lớn.
**Biến đổi lý thuyết số (NTT)** có ưu điểm chỉ làm việc với số nguyên, do đó kết quả được đảm bảo chính xác.

Biến đổi Fourier rời rạc dựa trên số phức và các căn đơn vị thứ $n$.
Để tính hiệu quả, ta dùng nhiều tính chất của các căn (ví dụ có một căn sinh ra tất cả các căn khác bằng lũy thừa).

Nhưng các tính chất tương tự cũng đúng với các căn đơn vị thứ $n$ trong số học modulo.
<!-- vi:them -->
> **Ghi chú của người dịch:** Bản gốc viết "primitive field", đúng ra là trường nguyên tố (prime field). Hai điều kiện dưới đây định nghĩa căn đơn vị **nguyên thủy** bậc $n$.
<!-- /vi:them -->

Một căn đơn vị thứ $n$ dưới một trường nguyên tố là một số $w_n$ thỏa:

$$\begin{align}
(w_n)^n &= 1 \pmod{p}, \\
(w_n)^k &\ne 1 \pmod{p}, \quad 1 \le k < n.
\end{align}$$

$n-1$ căn còn lại có thể nhận được dưới dạng lũy thừa của căn $w_n$.

Để áp dụng trong thuật toán FFT, ta cần tồn tại một căn cho một số $n$ là lũy thừa của 2, và cũng cho tất cả các lũy thừa nhỏ hơn.
Ta có thể nhận thấy tính chất thú vị sau:

$$\begin{align}
(w_n^2)^m = w_n^n &= 1 \pmod{p}, \quad \text{với } m = \frac{n}{2}\\
(w_n^2)^k = w_n^{2k} &\ne 1 \pmod{p}, \quad 1 \le k < m.
\end{align}$$

Như vậy nếu $w_n$ là căn đơn vị thứ $n$, thì $w_n^2$ là căn đơn vị thứ $\frac{n}{2}$.
Và do đó với mọi lũy thừa của hai nhỏ hơn đều tồn tại các căn bậc yêu cầu, và chúng có thể tính từ $w_n$.

Để tính DFT ngược, ta cần nghịch đảo $w_n^{-1}$ của $w_n$.
Nhưng với modulo nguyên tố, nghịch đảo luôn tồn tại.

Như vậy tất cả các tính chất ta cần từ các căn phức cũng có trong số học modulo, miễn là ta có modulo $p$ đủ lớn mà tồn tại căn đơn vị thứ $n$.

Ví dụ ta có thể lấy các giá trị sau: modulo $p = 7340033$, $w_{2^{20}} = 5$.
Nếu modulo này không đủ, ta cần tìm cặp khác.
Ta có thể dùng sự thật rằng với các modulo dạng $p = c 2^k + 1$ (và $p$ nguyên tố), luôn tồn tại căn đơn vị thứ $2^k$.
Có thể chứng minh rằng $g^c$ là căn đơn vị thứ $2^k$ như vậy, với $g$ là [căn nguyên thủy](primitive-root.md) của $p$.

```{.cpp file=fft_implementation_modular_arithmetic}
const int mod = 7340033;
const int root = 5;
const int root_1 = 4404020;
const int root_pw = 1 << 20;

void fft(vector<int> & a, bool invert) {
    int n = a.size();

    for (int i = 1, j = 0; i < n; i++) {
        int bit = n >> 1;
        for (; j & bit; bit >>= 1)
            j ^= bit;
        j ^= bit;

        if (i < j)
            swap(a[i], a[j]);
    }

    for (int len = 2; len <= n; len <<= 1) {
        int wlen = invert ? root_1 : root;
        for (int i = len; i < root_pw; i <<= 1)
            wlen = (int)(1LL * wlen * wlen % mod);

        for (int i = 0; i < n; i += len) {
            int w = 1;
            for (int j = 0; j < len / 2; j++) {
                int u = a[i+j], v = (int)(1LL * a[i+j+len/2] * w % mod);
                a[i+j] = u + v < mod ? u + v : u + v - mod;
                a[i+j+len/2] = u - v >= 0 ? u - v : u - v + mod;
                w = (int)(1LL * w * wlen % mod);
            }
        }
    }

    if (invert) {
        int n_1 = inverse(n, mod);
        for (int & x : a)
            x = (int)(1LL * x * n_1 % mod);
    }
}
```

Ở đây hàm `inverse` tính nghịch đảo modulo (xem [Nghịch đảo nhân modulo](module-inverse.md)).
Các hằng số `mod`, `root`, `root_pw` xác định module và căn, còn `root_1` là nghịch đảo của `root` modulo `mod`.

Trong thực tế cài đặt này chậm hơn cài đặt dùng số phức (do số lượng phép toán modulo rất lớn), nhưng nó có một số ưu điểm như dùng ít bộ nhớ hơn và không có sai số làm tròn.

## Nhân với modulo tùy ý { #multiplication-with-arbitrary-modulus }

Ở đây ta muốn đạt cùng mục tiêu như phần trước.
Nhân hai đa thức $A(x)$ và $B(x)$, và tính các hệ số modulo một số $M$ nào đó.
Biến đổi lý thuyết số chỉ hoạt động với một số nguyên tố nhất định.
Còn trường hợp khi modulo không có dạng mong muốn thì sao?

Một lựa chọn là thực hiện nhiều biến đổi lý thuyết số với các số nguyên tố khác nhau có dạng $c 2^k + 1$, sau đó áp dụng [Định lý phần dư Trung Hoa](chinese-remainder-theorem.md) để tính các hệ số cuối cùng.

Một lựa chọn khác là tách mỗi đa thức $A(x)$ và $B(x)$ thành hai đa thức nhỏ hơn

$$\begin{align}
A(x) &= A_1(x) + A_2(x) \cdot C \\
B(x) &= B_1(x) + B_2(x) \cdot C
\end{align}$$

với $C \approx \sqrt{M}$.

Sau đó tích của $A(x)$ và $B(x)$ có thể được biểu diễn là:

$$A(x) \cdot B(x) = A_1(x) \cdot B_1(x) + \left(A_1(x) \cdot B_2(x) + A_2(x) \cdot B_1(x)\right)\cdot C + \left(A_2(x) \cdot B_2(x)\right)\cdot C^2$$

Các đa thức $A_1(x)$, $A_2(x)$, $B_1(x)$ và $B_2(x)$ chỉ chứa các hệ số nhỏ hơn $\sqrt{M}$, do đó các hệ số của tất cả các tích xuất hiện đều nhỏ hơn $M \cdot n$, điều này thường đủ nhỏ để xử lý bằng các kiểu dấu phẩy động thông thường.

Cách tiếp cận này vì vậy yêu cầu tính các tích của các đa thức có hệ số nhỏ hơn (bằng cách dùng FFT và FFT ngược thông thường), và sau đó tích ban đầu có thể được khôi phục bằng phép cộng và nhân modulo trong $O(n)$ thời gian.

## Ứng dụng { #applications }

DFT có thể được dùng trong vô số bài toán khác, mà thoạt nhìn không liên quan gì đến việc nhân đa thức.

### Tất cả các tổng có thể { #all-possible-sums }

Ta được cho hai mảng $a[]$ và $b[]$.
Ta phải tìm tất cả các tổng có thể $a[i] + b[j]$, và với mỗi tổng đếm nó xuất hiện bao nhiêu lần.

Ví dụ với $a = [1,~ 2,~ 3]$ và $b = [2,~ 4]$ ta được:
tổng $3$ có thể đạt được theo $1$ cách, tổng $4$ cũng theo $1$ cách, $5$ theo $2$ cách, $6$ theo $1$ cách, $7$ theo $1$ cách.

Ta dựng cho các mảng $a$ và $b$ hai đa thức $A$ và $B$.
Các số của mảng sẽ đóng vai trò là số mũ trong đa thức ($a[i] \Rightarrow x^{a[i]}$); và hệ số của hạng này sẽ là số lần số đó xuất hiện trong mảng.

Sau đó, bằng cách nhân hai đa thức này trong $O(n \log n)$ thời gian, ta được một đa thức $C$, trong đó các số mũ sẽ cho ta biết tổng nào có thể đạt được, và các hệ số cho ta biết bao nhiêu lần.
Để minh họa trên ví dụ:

$$(1 x^1 + 1 x^2 + 1 x^3) (1 x^2 + 1 x^4) = 1 x^3 + 1 x^4 + 2 x^5 + 1 x^6 + 1 x^7$$

### Tất cả các tích vô hướng có thể { #all-possible-scalar-products }

Ta được cho hai mảng $a[]$ và $b[]$ có độ dài $n$.
Ta phải tính các tích của $a$ với mọi dịch chuyển vòng của $b$.

Ta tạo hai mảng mới có kích thước $2n$:
Ta đảo ngược $a$ và nối thêm $n$ số 0 vào nó.
Và ta chỉ nối $b$ với chính nó.
Khi ta nhân hai mảng này như các đa thức, và xem xét các hệ số $c[n-1],~ c[n],~ \dots,~ c[2n-2]$ của tích $c$, ta được:

$$c[k] = \sum_{i+j=k} a[i] b[j]$$

Và vì tất cả các phần tử $a[i] = 0$ với $i \ge n$:

$$c[k] = \sum_{i=0}^{n-1} a[i] b[k-i]$$

Dễ thấy rằng tổng này chỉ là tích vô hướng của vectơ $a$ với dịch chuyển vòng trái thứ $(k - (n - 1))$ của $b$.
Vậy các hệ số này là đáp án của bài toán, và ta vẫn có thể thu được nó trong $O(n \log n)$ thời gian.
Lưu ý ở đây rằng $c[2n-1]$ cũng cho ta dịch chuyển vòng thứ $n$ nhưng đó giống dịch chuyển vòng thứ $0$ nên ta không cần xét riêng nó trong đáp án.

### Hai dải { #two-stripes }

Ta được cho hai dải Boolean (các mảng vòng gồm các giá trị $0$ và $1$) $a$ và $b$.
Ta muốn tìm tất cả các cách gắn dải thứ nhất vào dải thứ hai, sao cho không ở vị trí nào ta có số $1$ của dải thứ nhất đứng cạnh số $1$ của dải thứ hai.

Bài toán thực tế không khác nhiều so với bài toán trước.
Gắn hai dải chỉ nghĩa là ta thực hiện một dịch chuyển vòng trên mảng thứ hai, và ta có thể gắn hai dải nếu tích vô hướng của hai mảng bằng $0$.

### So khớp xâu { #string-matching }

Ta được cho hai xâu, một văn bản $T$ và một mẫu $P$, gồm các chữ cái thường.
Ta phải tính tất cả các lần xuất hiện của mẫu trong văn bản.

Ta tạo một đa thức cho mỗi xâu ($T[i]$ và $P[I]$ là các số từ $0$ đến $25$ tương ứng với $26$ chữ cái của bảng chữ cái):

$$A(x) = a_0 x^0 + a_1 x^1 + \dots + a_{n-1} x^{n-1}, \quad n = |T|$$

với

$$a_i = \cos(\alpha_i) + i \sin(\alpha_i), \quad \alpha_i = \frac{2 \pi T[i]}{26}.$$

Và

$$B(x) = b_0 x^0 + b_1 x^1 + \dots + b_{m-1} x^{m-1}, \quad m = |P|$$

với

$$b_i = \cos(\beta_i) - i \sin(\beta_i), \quad \beta_i = \frac{2 \pi P[m-i-1]}{26}.$$

Lưu ý rằng biểu thức $P[m-i-1]$ đảo ngược mẫu một cách tường minh.

Hệ số thứ $(m-1+i)$ của tích hai đa thức $C(x) = A(x) \cdot B(x)$ sẽ cho ta biết, liệu mẫu có xuất hiện trong văn bản tại vị trí $i$ hay không.

$$c_{m-1+i} = \sum_{j = 0}^{m-1} a_{i+j} \cdot b_{m-1-j} = \sum_{j=0}^{m-1} \left(\cos(\alpha_{i+j}) + i \sin(\alpha_{i+j})\right) \cdot \left(\cos(\beta_j) - i \sin(\beta_j)\right)$$

với $\alpha_{i+j} = \frac{2 \pi T[i+j]}{26}$ và $\beta_j = \frac{2 \pi P[j]}{26}$

Nếu có khớp, thì $T[i+j] = P[j]$, và do đó $\alpha_{i+j} = \beta_j$.
Điều này cho (dùng đồng nhất thức lượng giác Pythagore):

$$\begin{align}
c_{m-1+i} &= \sum_{j = 0}^{m-1}  \left(\cos(\alpha_{i+j}) + i \sin(\alpha_{i+j})\right) \cdot \left(\cos(\alpha_{i+j}) - i \sin(\alpha_{i+j})\right) \\
&= \sum_{j = 0}^{m-1} \cos(\alpha_{i+j})^2 + \sin(\alpha_{i+j})^2 = \sum_{j = 0}^{m-1} 1 = m
\end{align}$$

<!-- vi:them -->
> **Ghi chú của người dịch:** Bản gốc viết $a_{i+1} \cdot b_{m-1-j}$ ở câu sau; theo công thức phía trên thì chỉ số đúng phải là $a_{i+j}$.
<!-- /vi:them -->

Nếu không có khớp, thì ít nhất một ký tự khác, dẫn đến ít nhất một trong các tích $a_{i+1} \cdot b_{m-1-j}$ không bằng $1$, dẫn đến hệ số $c_{m-1+i} \ne m$.

### So khớp xâu với ký tự đại diện { #string-matching-with-wildcards }

Đây là mở rộng của bài toán trước.
Lần này ta cho phép mẫu chứa ký tự đại diện $\*$, có thể khớp mọi chữ cái có thể.
Ví dụ mẫu $a*c$ xuất hiện trong văn bản $abccaacc$ tại đúng ba vị trí, tại chỉ số $0$, chỉ số $4$ và chỉ số $5$.

Ta tạo đúng các đa thức như vậy, ngoại trừ ta đặt $b_i = 0$ nếu $P[m-i-1] = *$.
Nếu $x$ là số ký tự đại diện trong $P$, thì ta sẽ có khớp của $P$ trong $T$ tại chỉ số $i$ nếu $c_{m-1+i} = m - x$.

## Bài tập luyện tập { #practice-problems }

- [SPOJ - POLYMUL](http://www.spoj.com/problems/POLYMUL/)
- [SPOJ - MAXMATCH](http://www.spoj.com/problems/MAXMATCH/)
- [SPOJ - ADAMATCH](http://www.spoj.com/problems/ADAMATCH/)
- [Codeforces - Yet Another String Matching Problem](http://codeforces.com/problemset/problem/954/I)
- [Codeforces - Lightsabers (hard)](http://codeforces.com/problemset/problem/958/F3)
- [Codeforces - Running Competition](https://codeforces.com/contest/1398/problem/G)
- [Kattis - A+B Problem](https://open.kattis.com/problems/aplusb)
- [Kattis - K-Inversions](https://open.kattis.com/problems/kinversions)
- [Codeforces - Dasha and cyclic table](http://codeforces.com/contest/754/problem/E)
- [CodeChef - Expected Number of Customers](https://www.codechef.com/COOK112A/problems/MMNN01)
- [CodeChef - Power Sum](https://www.codechef.com/SEPT19A/problems/PSUM)
- [Codeforces - Centroid Probabilities](https://codeforces.com/problemset/problem/1667/E)
