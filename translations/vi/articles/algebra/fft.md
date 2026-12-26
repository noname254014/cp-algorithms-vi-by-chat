---
tags:
  - Translated
e_maxx_link: fft_multiply
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/fft.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Biến đổi Fourier nhanh

Bài viết này trình bày một thuật toán cho phép nhân hai đa thức độ dài $n$ trong $O(n \log n)$, tốt hơn phép nhân trực tiếp có độ phức tạp $O(n^2)$.
Hiển nhiên, phép nhân hai số dài cũng có thể quy về phép nhân đa thức, nên có thể nhân hai số dài trong $O(n \log n)$, với $n$ là số chữ số của chúng.

Phát minh **biến đổi Fourier nhanh (FFT)** thường được ghi công cho Cooley và Tukey, những người công bố thuật toán vào năm 1965.
Tuy nhiên, FFT thực tế đã được phát hiện nhiều lần trước đó, nhưng tầm quan trọng của nó chưa được nhận ra cho đến khi máy tính hiện đại ra đời.
Một số nhà nghiên cứu cho rằng Runge và König đã phát hiện FFT vào năm 1924.
Thực ra Gauss đã phát triển một phương pháp như vậy từ năm 1805 nhưng chưa từng công bố.

Lưu ý, thuật toán FFT trình bày ở đây chạy trong $O(n \log n)$ nhưng không thể nhân các đa thức tùy ý lớn với hệ số tùy ý lớn, hay nhân các số nguyên tùy ý lớn.
Thuật toán có thể xử lý tốt đa thức cỡ $10^5$ với hệ số nhỏ, hoặc nhân hai số cỡ $10^6$, thường đủ cho các bài toán lập trình thi đấu.
Khi nhân các số lớn hơn $10^6$ bit, miền giá trị và độ chính xác của số dấu phẩy động dùng trong phép tính sẽ không đủ để bảo đảm kết quả cuối chính xác; tuy nhiên, có những biến thể phức tạp hơn hỗ trợ phép nhân đa thức/số nguyên tùy ý lớn.
Ví dụ, năm 1971 Schönhage và Strassen phát triển một biến thể nhân các số tùy ý lớn bằng cách áp dụng FFT đệ quy trên các cấu trúc vành, với thời gian $O(n \log n \log \log n)$.
Gần đây hơn, năm 2019, Harvey và van der Hoeven công bố một thuật toán có thời gian thật sự $O(n \log n)$.

## Biến đổi Fourier rời rạc

Xét đa thức bậc $n - 1$:

$$A(x) = a_0 x^0 + a_1 x^1 + \dots + a_{n-1} x^{n-1}$$

Không mất tính tổng quát, giả sử $n$ — số hệ số — là lũy thừa của $2$.
Nếu $n$ không phải lũy thừa của $2$, ta thêm các số hạng còn thiếu $a_i x^i$ với hệ số $a_i = 0$.

Lý thuyết số phức cho biết phương trình $x^n = 1$ có $n$ nghiệm phức (gọi là căn bậc $n$ của đơn vị), có dạng $w_{n, k} = e^{\frac{2 k \pi i}{n}}$ với $k = 0 \dots n-1$.
Các số phức này còn có một số tính chất thú vị:
chẳng hạn, căn bậc $n$ chính $w_n = w_{n, 1} = e^{\frac{2 \pi i}{n}}$ có thể dùng để biểu diễn mọi căn bậc $n$ khác: $w_{n, k} = (w_n)^k$.

**Biến đổi Fourier rời rạc (DFT)** của đa thức $A(x)$ (hay tương đương, của vectơ hệ số $(a_0, a_1, \dots, a_{n-1})$) được định nghĩa là các giá trị của đa thức tại các điểm $x = w_{n, k}$, tức vectơ:

$$\begin{align}
\text{DFT}(a_0, a_1, \dots, a_{n-1}) &= (y_0, y_1, \dots, y_{n-1}) \\
&= (A(w_{n, 0}), A(w_{n, 1}), \dots, A(w_{n, n-1})) \\
&= (A(w_n^0), A(w_n^1), \dots, A(w_n^{n-1}))
\end{align}$$

Tương tự, ta định nghĩa **biến đổi Fourier rời rạc ngược**:
DFT ngược của các giá trị của đa thức $(y_0, y_1, \dots, y_{n-1})$ là các hệ số của đa thức $(a_0, a_1, \dots, a_{n-1})$.

$$\text{InverseDFT}(y_0, y_1, \dots, y_{n-1}) = (a_0, a_1, \dots, a_{n-1})$$

Như vậy, nếu DFT trực tiếp tính giá trị của đa thức tại các căn bậc $n$ của đơn vị, thì DFT ngược khôi phục các hệ số của đa thức từ những giá trị đó.

### Ứng dụng DFT: nhân đa thức nhanh

Cho hai đa thức $A$ và $B$.
Ta tính DFT của mỗi đa thức: $\text{DFT}(A)$ và $\text{DFT}(B)$.

Điều gì xảy ra khi nhân hai đa thức?
Hiển nhiên, tại mỗi điểm, các giá trị của chúng được nhân với nhau:

$$(A \cdot B)(x) = A(x) \cdot B(x).$$

Điều này có nghĩa, nếu nhân từng phần tử của vectơ $\text{DFT}(A)$ với phần tử tương ứng của vectơ $\text{DFT}(B)$, ta thu được chính DFT của đa thức tích $A \cdot B$:

$$\text{DFT}(A \cdot B) = \text{DFT}(A) \cdot \text{DFT}(B)$$

Cuối cùng, áp dụng DFT ngược, ta có:

$$A \cdot B = \text{InverseDFT}(\text{DFT}(A) \cdot \text{DFT}(B))$$

Ở vế phải, tích của hai DFT là tích từng cặp phần tử tương ứng trong các vectơ.
Phép tính này thực hiện trong $O(n)$.
Nếu tính được DFT và DFT ngược trong $O(n \log n)$, ta có thể nhân hai đa thức (và do đó cả hai số dài) với cùng độ phức tạp.

Lưu ý, hai đa thức cần có cùng bậc.
Nếu không, hai vectơ kết quả của DFT sẽ có độ dài khác nhau.
Ta có thể bổ sung các hệ số có giá trị $0$ để bảo đảm điều này.

Ngoài ra, vì tích của hai đa thức có bậc $2 (n - 1)$, ta phải tăng gấp đôi bậc của mỗi đa thức (cũng bằng cách thêm các hệ số $0$).
Không thể khôi phục đa thức cần tìm với $2n - 1$ hệ số từ một vectơ chỉ có $n$ giá trị.

### Biến đổi Fourier nhanh

**Biến đổi Fourier nhanh** là phương pháp tính DFT trong $O(n \log n)$.
Ý tưởng cơ bản của FFT là chia để trị.
Ta chia vectơ hệ số của đa thức thành hai vectơ, tính đệ quy DFT cho từng vectơ rồi kết hợp kết quả để tính DFT của đa thức ban đầu.

Xét đa thức $A(x)$ bậc $n - 1$, trong đó $n$ là lũy thừa của $2$ và $n > 1$:

$$A(x) = a_0 x^0 + a_1 x^1 + \dots + a_{n-1} x^{n-1}$$

Ta chia đa thức thành hai đa thức nhỏ hơn: một đa thức chỉ chứa các hệ số ở vị trí chẵn, đa thức kia chứa các hệ số ở vị trí lẻ:

$$\begin{align}
A_0(x) &= a_0 x^0 + a_2 x^1 + \dots + a_{n-2} x^{\frac{n}{2}-1} \\
A_1(x) &= a_1 x^0 + a_3 x^1 + \dots + a_{n-1} x^{\frac{n}{2}-1}
\end{align}$$

Dễ thấy

$$A(x) = A_0(x^2) + x A_1(x^2).$$

Các đa thức $A_0$ và $A_1$ chỉ có một nửa số hệ số so với $A$.
Nếu tính được $\text{DFT}(A)$ trong thời gian tuyến tính từ $\text{DFT}(A_0)$ và $\text{DFT}(A_1)$, ta có hệ thức truy hồi độ phức tạp $T_{\text{DFT}}(n) = 2 T_{\text{DFT}}\left(\frac{n}{2}\right) + O(n)$, theo đó định lý chủ cho ta $T_{\text{DFT}}(n) = O(n \log n)$.

Hãy xem cách thực hiện điều này.

Giả sử ta đã tính được các vectơ $\left(y_k^0\right)_{k=0}^{n/2-1} = \text{DFT}(A_0)$ và $\left(y_k^1\right)_{k=0}^{n/2-1} = \text{DFT}(A_1)$.
Ta cần tìm biểu thức cho $\left(y_k\right)_{k=0}^{n-1} = \text{DFT}(A)$.

Với $\frac{n}{2}$ giá trị đầu tiên, ta có thể dùng đẳng thức $A(x) = A_0(x^2) + x A_1(x^2)$ đã nêu:

$$y_k = y_k^0 + w_n^k y_k^1, \quad k = 0 \dots \frac{n}{2} - 1.$$

Với $\frac{n}{2}$ giá trị còn lại, cần tìm một biểu thức hơi khác:

$$\begin{align}
y_{k+n/2} &= A\left(w_n^{k+n/2}\right) \\
&= A_0\left(w_n^{2k+n}\right) + w_n^{k + n/2} A_1\left(w_n^{2k+n}\right) \\
&= A_0\left(w_n^{2k} w_n^n\right) + w_n^k w_n^{n/2} A_1\left(w_n^{2k} w_n^n\right) \\
&= A_0\left(w_n^{2k}\right) - w_n^k A_1\left(w_n^{2k}\right) \\
&= y_k^0 - w_n^k y_k^1
\end{align}$$

Ở đây ta lại dùng $A(x) = A_0(x^2) + x A_1(x^2)$ cùng hai đẳng thức $w_n^n = 1$ và $w_n^{n/2} = -1$.

Vậy ta có các công thức cần thiết để tính toàn bộ vectơ $(y_k)$:

$$\begin{align}
y_k &= y_k^0 + w_n^k y_k^1, &\quad k = 0 \dots \frac{n}{2} - 1, \\
y_{k+n/2} &= y_k^0 - w_n^k y_k^1, &\quad k = 0 \dots \frac{n}{2} - 1.
\end{align}$$

(Mẫu phép tính $a + b$ và $a - b$ này đôi khi được gọi là **phép cánh bướm**.)

Như vậy, ta đã biết cách tính DFT trong $O(n \log n)$.

### FFT ngược

Cho vectơ $(y_0, y_1, \dots y_{n-1})$ — các giá trị của đa thức $A$ bậc $n - 1$ tại các điểm $x = w_n^k$.
Ta muốn khôi phục các hệ số $(a_0, a_1, \dots, a_{n-1})$ của đa thức.
Bài toán này được gọi là **nội suy** và có các thuật toán tổng quát để giải.
Tuy nhiên, trong trường hợp đặc biệt này (vì ta biết các điểm là căn của đơn vị), có thể xây dựng một thuật toán đơn giản hơn nhiều, gần như giống FFT trực tiếp.

Theo định nghĩa, có thể viết DFT dưới dạng ma trận:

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

Ma trận này được gọi là **ma trận Vandermonde**.

Do đó, ta có thể tính vectơ $(a_0, a_1, \dots, a_{n-1})$ bằng cách nhân vectơ $(y_0, y_1, \dots y_{n-1})$ từ bên trái với nghịch đảo của ma trận:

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

Có thể kiểm tra nhanh và thấy nghịch đảo của ma trận có dạng:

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

Vì vậy, ta thu được công thức:

$$a_k = \frac{1}{n} \sum_{j=0}^{n-1} y_j w_n^{-k j}$$

So sánh với công thức tính $y_k$:

$$y_k = \sum_{j=0}^{n-1} a_j w_n^{k j},$$

ta nhận thấy hai bài toán gần như giống nhau. Do đó, có thể tìm các hệ số $a_k$ bằng cùng thuật toán chia để trị và FFT trực tiếp; chỉ cần thay $w_n^k$ bằng $w_n^{-k}$ rồi chia các hệ số kết quả cho $n$.

Vì vậy, tính DFT ngược gần như giống tính DFT trực tiếp và cũng thực hiện được trong $O(n \log n)$.

### Cài đặt

Dưới đây là một **cách cài đặt FFT đệ quy** đơn giản, trong đó cùng một hàm thực hiện cả FFT thuận và FFT ngược vì khác biệt giữa chúng rất nhỏ.
Ta dùng kiểu số phức trong C++ STL để lưu số phức.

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

Hàm nhận một vectơ hệ số, tính DFT hoặc DFT ngược rồi lưu kết quả lại trong chính vectơ đó.
Tham số $\text{invert}$ cho biết cần tính DFT trực tiếp hay DFT ngược.
Trước tiên, hàm kiểm tra độ dài vectơ có bằng một hay không; nếu có thì không cần làm gì.
Nếu không, ta chia vectơ $a$ thành hai vectơ $a0$ và $a1$, rồi tính đệ quy DFT của mỗi vectơ.
Sau đó, ta khởi tạo $wn$ và biến $w$ lưu lũy thừa hiện tại của $wn$.
Cuối cùng, tính các giá trị DFT theo những công thức ở trên.

Nếu cờ $\text{invert}$ được bật, ta thay $wn$ bằng $wn^{-1}$ và chia mỗi giá trị kết quả cho $2$. Vì việc này được thực hiện ở từng mức đệ quy nên cuối cùng các giá trị được chia cho $n$.

Dùng hàm này, ta có thể tạo hàm **nhân hai đa thức**:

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

Hàm này dùng cho đa thức có hệ số nguyên, nhưng cũng có thể điều chỉnh để dùng với các kiểu dữ liệu khác.
Do phép tính trên số phức có sai số, cuối cùng cần làm tròn các hệ số kết quả.

Hàm **nhân** hai số dài gần như không khác hàm nhân đa thức.
Sau đó, chỉ cần chuẩn hóa số:

```cpp
    int carry = 0;
    for (int i = 0; i < n; i++)
        result[i] += carry;
        carry = result[i] / 10;
        result[i] %= 10;
    }
```

Độ dài tích của hai số không bao giờ vượt quá tổng độ dài của chúng, nên kích thước vectơ đủ để thực hiện mọi phép truyền nhớ.

### Cài đặt cải tiến: tính tại chỗ

Để tăng hiệu quả, ta chuyển từ cách cài đặt đệ quy sang cách lặp.
Trong cách cài đặt đệ quy phía trên, ta tách vectơ $a$ thành hai vectơ riêng: các phần tử ở vị trí chẵn được đưa vào một vectơ tạm, còn các phần tử ở vị trí lẻ được đưa vào vectơ kia.
Tuy nhiên, nếu sắp xếp lại các phần tử theo một thứ tự nhất định, ta không cần tạo những vectơ tạm đó; mọi phép tính có thể thực hiện “tại chỗ”, ngay trong vectơ $A$.

Lưu ý ở mức đệ quy đầu tiên, các phần tử có bit thấp nhất của vị trí bằng $0$ được đưa vào vectơ $a_0$, còn các phần tử có bit thấp nhất bằng $1$ được đưa vào $a_1$.
Ở mức đệ quy thứ hai, điều tương tự xảy ra nhưng xét bit thấp thứ hai, v.v.
Vì vậy, nếu đảo ngược các bit của vị trí mỗi hệ số rồi sắp xếp theo giá trị sau khi đảo bit, ta được thứ tự cần thiết; phép sắp xếp này gọi là **hoán vị đảo bit**.

Ví dụ, thứ tự cần có khi $n = 8$ là:

$$a = \bigg\{ \Big[ (a_0, a_4), (a_2, a_6) \Big], \Big[ (a_1, a_5), (a_3, a_7) \Big] \bigg\}$$

Ở mức đệ quy đầu tiên (được bao bởi ngoặc nhọn), vectơ được chia thành hai phần $[a_0, a_2, a_4, a_6]$ và $[a_1, a_3, a_5, a_7]$.
Trong hoán vị đảo bit, việc này tương ứng với chia vectơ thành hai nửa: $\frac{n}{2}$ phần tử đầu và $\frac{n}{2}$ phần tử cuối.
Sau đó, gọi đệ quy trên mỗi nửa.
Thay mỗi phần tử bằng kết quả DFT của phần tử đó (tức DFT của nửa đầu và nửa sau trong vectơ $a$), ta được:

$$a = \bigg\{ \Big[y_0^0, y_1^0, y_2^0, y_3^0\Big], \Big[y_0^1, y_1^1, y_2^1, y_3^1 \Big] \bigg\}$$

Bây giờ ta muốn kết hợp hai DFT thành DFT của toàn bộ vectơ.
Thứ tự phần tử đã phù hợp, nên có thể thực hiện phép ghép trực tiếp trong vectơ.
Ta lấy các phần tử $y_0^0$ và $y_0^1$ rồi áp dụng phép biến đổi cánh bướm.
Hai giá trị mới nằm đúng vị trí của hai giá trị ban đầu:

$$a = \bigg\{ \Big[y_0^0 + w_n^0 y_0^1, y_1^0, y_2^0, y_3^0\Big], \Big[y_0^0 - w_n^0 y_0^1, y_1^1, y_2^1, y_3^1\Big] \bigg\}$$

Tương tự, ta áp dụng phép biến đổi cánh bướm cho $y_1^0$ và $y_1^1$, lưu kết quả tại vị trí của chúng, rồi tiếp tục với các phần tử khác. Kết quả là:

$$a = \bigg\{ \Big[y_0^0 + w_n^0 y_0^1, y_1^0 + w_n^1 y_1^1, y_2^0 + w_n^2 y_2^1, y_3^0 + w_n^3 y_3^1\Big], \Big[y_0^0 - w_n^0 y_0^1, y_1^0 - w_n^1 y_1^1, y_2^0 - w_n^2 y_2^1, y_3^0 - w_n^3 y_3^1\Big] \bigg\}$$

Như vậy, ta đã tính được DFT cần tìm từ vectơ $a$.

Ở đây ta chỉ mô tả quá trình tính DFT ở mức đệ quy đầu tiên, nhưng cách làm cũng áp dụng cho mọi mức khác.
Do đó, sau khi áp dụng hoán vị đảo bit, ta có thể tính DFT tại chỗ mà không cần thêm bộ nhớ.

Cách này cũng cho phép bỏ đệ quy.
Ta bắt đầu ở mức thấp nhất, tức chia vectơ thành các cặp rồi áp dụng phép biến đổi cánh bướm.
Kết quả là vectơ $a$ đã được áp dụng các phép tính của mức cuối cùng.

Ở bước tiếp theo, ta chia vectơ thành các đoạn kích thước $4$ rồi lại áp dụng phép biến đổi cánh bướm, thu được DFT cho từng khối kích thước $4$.
Tiếp tục như vậy.
Cuối cùng, ta có kết quả DFT của hai nửa vectơ $a$; áp dụng phép biến đổi cánh bướm sẽ cho DFT của toàn bộ vectơ $a$.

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

Trước tiên, ta áp dụng hoán vị đảo bit bằng cách đổi chỗ mỗi phần tử với phần tử ở vị trí đã đảo bit.
Sau đó, trong $\log n - 1$ trạng thái của thuật toán, ta tính DFT cho từng khối có kích thước tương ứng $\text{len}$.
Tất cả các khối đó dùng cùng căn bậc đơn vị $\text{wlen}$.
Ta duyệt các khối rồi áp dụng phép biến đổi cánh bướm cho từng khối.

Có thể tối ưu thêm phép đảo bit.
Trong cách cài đặt trước, ta duyệt mọi bit của chỉ số để tạo chỉ số đảo bit.
Ta cũng có thể đảo bit theo cách khác.

Giả sử $j$ đã là giá trị đảo bit của $i$.
Khi chuyển sang $i + 1$, ta tăng $i$ và cũng phải tăng $j$, nhưng theo “hệ số đảo”.
Trong hệ nhị phân thông thường, cộng một tương đương đổi tất cả các bit $1$ ở cuối thành $0$ và đổi bit $0$ ngay trước chúng thành $1$.
Tương đương, trong “hệ số đảo”, ta đổi tất cả các bit $1$ ở đầu, rồi đổi bit $0$ tiếp theo.

Từ đó ta có cách cài đặt sau:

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
Điều này đặc biệt hữu ích khi kích thước $n$ giống nhau trong mọi lần gọi.
Ngay cả khi chỉ cần gọi ba lần (số lần cần thiết để nhân hai đa thức), hiệu quả cũng đáng kể.
Ta cũng có thể tính trước mọi căn của đơn vị và các lũy thừa của chúng.

## Biến đổi số học

Bây giờ ta thay đổi mục tiêu đôi chút.
Ta vẫn muốn nhân hai đa thức trong $O(n \log n)$, nhưng lần này cần tính các hệ số theo modulo một số nguyên tố $p$.
Tất nhiên, ta có thể dùng DFT thông thường rồi lấy modulo kết quả.
Tuy nhiên, cách đó có thể gây sai số làm tròn, nhất là khi xử lý các số lớn.
**Biến đổi số học (NTT)** có ưu điểm là chỉ thao tác với số nguyên nên bảo đảm kết quả chính xác.

Biến đổi Fourier rời rạc dựa trên số phức và các căn bậc $n$ của đơn vị.
Để tính hiệu quả, ta tận dụng nhiều tính chất của các căn này (chẳng hạn, có một căn sinh ra mọi căn khác bằng phép lũy thừa).

Các tính chất tương tự cũng đúng với căn bậc $n$ của đơn vị trong số học modulo.
Một căn bậc $n$ của đơn vị trong một trường là số $w_n$ thỏa mãn:

$$\begin{align}
(w_n)^n &= 1 \pmod{p}, \\
(w_n)^k &\ne 1 \pmod{p}, \quad 1 \le k < n.
\end{align}$$

$n-1$ căn còn lại có thể thu được bằng các lũy thừa của căn $w_n$.

Để áp dụng vào FFT, ta cần có căn bậc $n$ với một $n$ là lũy thừa của $2$, đồng thời có các căn cho mọi lũy thừa nhỏ hơn.
Ta nhận thấy tính chất thú vị sau:

$$\begin{align}
(w_n^2)^m = w_n^n &= 1 \pmod{p}, \quad \text{with } m = \frac{n}{2}\\
(w_n^2)^k = w_n^{2k} &\ne 1 \pmod{p}, \quad 1 \le k < m.
\end{align}$$

Vì vậy, nếu $w_n$ là căn bậc $n$ của đơn vị thì $w_n^2$ là căn bậc $\frac{n}{2}$ của đơn vị.
Do đó, mọi lũy thừa nhỏ hơn của $2$ cũng có căn với bậc tương ứng và có thể tính từ $w_n$.

Để tính DFT ngược, ta cần nghịch đảo $w_n^{-1}$ của $w_n$.
Với modulo nguyên tố, nghịch đảo này luôn tồn tại.

Như vậy, các tính chất cần thiết của căn phức cũng có trong số học modulo, miễn là modulo $p$ đủ lớn và tồn tại căn bậc $n$ của đơn vị.

Ví dụ, có thể chọn modulo $p = 7340033$ và $w_{2^{20}} = 5$.
Nếu modulo này không đủ lớn thì cần chọn cặp khác.
Ta có thể dùng tính chất: với modulo có dạng $p = c 2^k + 1$ (và $p$ là số nguyên tố), luôn tồn tại căn bậc $2^k$ của đơn vị.
Có thể chứng minh $g^c$ là căn bậc $2^k$ đó, trong đó $g$ là [căn nguyên thủy](primitive-root.md) modulo $p$.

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

Hàm `inverse` tính nghịch đảo modulo (xem [Nghịch đảo nhân modulo](module-inverse.md)).
Các hằng `mod`, `root`, `root_pw` xác định modulo và căn; `root_1` là nghịch đảo của `root` theo modulo `mod`.

Trên thực tế, cách cài đặt này chậm hơn cách dùng số phức (do có rất nhiều phép modulo), nhưng có một số ưu điểm như dùng ít bộ nhớ hơn và không có sai số làm tròn.

## Nhân theo modulo tùy ý

Ở đây ta vẫn muốn đạt mục tiêu như phần trước: nhân hai đa thức $A(x)$ và $B(x)$ rồi tính các hệ số theo một modulo $M$ bất kỳ.
Biến đổi số học chỉ áp dụng được với một số nguyên tố nhất định.
Vậy nếu modulo không có dạng phù hợp thì sao?

Một lựa chọn là thực hiện nhiều phép biến đổi số học với các số nguyên tố khác nhau có dạng $c 2^k + 1$, sau đó dùng [định lý phần dư Trung Hoa](chinese-remainder-theorem.md) để tính các hệ số cuối cùng.

Một lựa chọn khác là phân rã mỗi đa thức $A(x)$ và $B(x)$ thành hai đa thức nhỏ hơn:

$$\begin{align}
A(x) &= A_1(x) + A_2(x) \cdot C \\
B(x) &= B_1(x) + B_2(x) \cdot C
\end{align}$$

với $C \approx \sqrt{M}$.

Khi đó, tích của $A(x)$ và $B(x)$ có thể viết thành:

$$A(x) \cdot B(x) = A_1(x) \cdot B_1(x) + \left(A_1(x) \cdot B_2(x) + A_2(x) \cdot B_1(x)\right)\cdot C + \left(A_2(x) \cdot B_2(x)\right)\cdot C^2$$

Các đa thức $A_1(x)$, $A_2(x)$, $B_1(x)$ và $B_2(x)$ chỉ có hệ số nhỏ hơn $\sqrt{M}$, nên các hệ số của mọi tích xuất hiện đều nhỏ hơn $M \cdot n$. Giá trị này thường đủ nhỏ để xử lý bằng các kiểu dấu phẩy động thông dụng.

Vì vậy, cách tiếp cận này cần tính tích các đa thức có hệ số nhỏ hơn (dùng FFT thông thường và FFT ngược), rồi khôi phục tích ban đầu bằng phép cộng và nhân modulo trong $O(n)$.

## Ứng dụng

DFT có thể được dùng trong rất nhiều bài toán thoạt nhìn không liên quan đến phép nhân đa thức.

### Mọi tổng có thể tạo được

Cho hai mảng $a[]$ và $b[]$.
Ta cần tìm mọi tổng có thể có dạng $a[i] + b[j]$ và đếm số cách tạo ra mỗi tổng.

Ví dụ, với $a = [1,~ 2,~ 3]$ và $b = [2,~ 4]$, ta có:
tổng $3$ tạo được theo $1$ cách, tổng $4$ cũng theo $1$ cách, tổng $5$ theo $2$ cách, còn tổng $6$ và $7$ mỗi tổng theo $1$ cách.

Ta xây dựng hai đa thức $A$ và $B$ tương ứng với các mảng $a$ và $b$.
Các giá trị trong mảng trở thành số mũ của đa thức ($a[i] \Rightarrow x^{a[i]}$), còn hệ số của mỗi số hạng là số lần giá trị đó xuất hiện trong mảng.

Sau đó, nhân hai đa thức trong $O(n \log n)$ để thu được đa thức $C$. Số mũ cho biết tổng nào có thể tạo được, còn hệ số cho biết số cách tạo tổng đó.
Ví dụ:

$$(1 x^1 + 1 x^2 + 1 x^3) (1 x^2 + 1 x^4) = 1 x^3 + 1 x^4 + 2 x^5 + 1 x^6 + 1 x^7$$

### Mọi tích vô hướng có thể tạo được

Cho hai mảng $a[]$ và $b[]$ có độ dài $n$.
Ta cần tính tích vô hướng giữa $a$ và mọi phép dịch vòng của $b$.

Ta tạo hai mảng mới có kích thước $2n$:
đảo ngược $a$ rồi nối thêm $n$ số $0$ vào cuối, còn $b$ thì nối với chính nó.
Nhân hai mảng này như các đa thức rồi xét các hệ số $c[n-1],~ c[n],~ \dots,~ c[2n-2]$ của tích $c$, ta được:

$$c[k] = \sum_{i+j=k} a[i] b[j]$$

Vì $a[i] = 0$ với $i \ge n$, nên

$$c[k] = \sum_{i=0}^{n-1} a[i] b[k-i]$$

Dễ thấy tổng này chính là tích vô hướng của vectơ $a$ với phép dịch vòng trái thứ $(k - (n - 1))$ của $b$.
Do đó, các hệ số này là đáp án và vẫn được tính trong $O(n \log n)$.
Lưu ý, $c[2n-1]$ cũng cho tích vô hướng của phép dịch vòng thứ $n$, nhưng phép dịch đó giống phép dịch thứ $0$, nên không cần xét riêng trong đáp án.

### Hai dải

Cho hai dải Boolean (mảng vòng gồm các giá trị $0$ và $1$) $a$ và $b$.
Ta muốn tìm mọi cách ghép dải thứ nhất với dải thứ hai sao cho ở mọi vị trí, giá trị $1$ của dải thứ nhất không nằm cạnh giá trị $1$ của dải thứ hai.

Bài toán này không khác nhiều so với bài trước.
Ghép hai dải có nghĩa là dịch vòng mảng thứ hai; ta có thể ghép chúng nếu tích vô hướng của hai mảng bằng $0$.

### So khớp chuỗi

Cho hai chuỗi: văn bản $T$ và mẫu $P$, chỉ gồm chữ cái thường.
Ta cần tìm mọi vị trí xuất hiện của mẫu trong văn bản.

Với mỗi chuỗi, ta tạo một đa thức (giá trị $T[i]$ và $P[I]$ là các số từ $0$ đến $25$, tương ứng với 26 chữ cái trong bảng chữ cái):

$$A(x) = a_0 x^0 + a_1 x^1 + \dots + a_{n-1} x^{n-1}, \quad n = |T|$$

trong đó

$$a_i = \cos(\alpha_i) + i \sin(\alpha_i), \quad \alpha_i = \frac{2 \pi T[i]}{26}.$$

Và

$$B(x) = b_0 x^0 + b_1 x^1 + \dots + b_{m-1} x^{m-1}, \quad m = |P|$$

trong đó

$$b_i = \cos(\beta_i) - i \sin(\beta_i), \quad \beta_i = \frac{2 \pi P[m-i-1]}{26}.$$

Lưu ý biểu thức $P[m-i-1]$ đảo ngược mẫu.

Hệ số thứ $(m-1+i)$ của tích hai đa thức $C(x) = A(x) \cdot B(x)$ cho biết mẫu có xuất hiện trong văn bản tại vị trí $i$ hay không:

$$c_{m-1+i} = \sum_{j = 0}^{m-1} a_{i+j} \cdot b_{m-1-j} = \sum_{j=0}^{m-1} \left(\cos(\alpha_{i+j}) + i \sin(\alpha_{i+j})\right) \cdot \left(\cos(\beta_j) - i \sin(\beta_j)\right)$$

với $\alpha_{i+j} = \frac{2 \pi T[i+j]}{26}$ và $\beta_j = \frac{2 \pi P[j]}{26}$.

Nếu hai chuỗi khớp thì $T[i+j] = P[j]$, do đó $\alpha_{i+j} = \beta_j$.
Dùng đẳng thức lượng giác Pythagore, ta được:

$$\begin{align}
c_{m-1+i} &= \sum_{j = 0}^{m-1}  \left(\cos(\alpha_{i+j}) + i \sin(\alpha_{i+j})\right) \cdot \left(\cos(\alpha_{i+j}) - i \sin(\alpha_{i+j})\right) \\
&= \sum_{j = 0}^{m-1} \cos(\alpha_{i+j})^2 + \sin(\alpha_{i+j})^2 = \sum_{j = 0}^{m-1} 1 = m
\end{align}$$

Nếu không khớp, sẽ có ít nhất một ký tự khác nhau, khiến một trong các tích $a_{i+1} \cdot b_{m-1-j}$ khác $1$, từ đó hệ số $c_{m-1+i} \ne m$.

### So khớp chuỗi có ký tự đại diện

Đây là phần mở rộng của bài toán trước.
Lần này, mẫu có thể chứa ký tự đại diện $\*$, khớp với mọi chữ cái.
Ví dụ, mẫu $a*c$ xuất hiện trong văn bản $abccaacc$ tại đúng ba vị trí: chỉ số $0$, $4$ và $5$.

Ta tạo đúng các đa thức như trước, ngoại trừ đặt $b_i = 0$ nếu $P[m-i-1] = *$.
Nếu $x$ là số ký tự đại diện trong $P$, mẫu $P$ khớp với $T$ tại chỉ số $i$ khi $c_{m-1+i} = m - x$.

## Bài tập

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
