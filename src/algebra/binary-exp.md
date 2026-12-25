---
tags:
  - Translated
e_maxx_link: binary_pow
---

# Lũy thừa nhị phân { #binary-exponentiation }

Lũy thừa nhị phân (binary exponentiation, còn gọi là lũy thừa bằng cách bình phương) là một mẹo cho phép tính $a^n$, với $n$ là số nguyên không âm, chỉ bằng $O(\log n)$ phép nhân (thay vì $O(n)$ phép nhân như cách làm trực tiếp).

Nó cũng có những ứng dụng quan trọng trong nhiều bài toán không liên quan đến số học, vì
nó dùng được với mọi phép toán có tính chất **kết hợp**:

$$(X \cdot Y) \cdot Z = X \cdot (Y \cdot Z)$$

Hiển nhiên nhất, điều này áp dụng cho phép nhân modulo, phép nhân ma trận và
các bài toán khác mà ta sẽ bàn bên dưới.

## Thuật toán { #algorithm }

Cách làm trực tiếp để nâng $a$ lên lũy thừa $n$ là thực hiện phép nhân với $a$ tổng cộng $n - 1$ lần:
$a^{n} = a \cdot a \cdot \ldots \cdot a$. Tuy nhiên, cách này không thực tế khi $a$ hoặc $n$ lớn.

$a^{b+c} = a^b \cdot a^c$ và $a^{2b} = a^b \cdot a^b = (a^b)^2$.

Ý tưởng của lũy thừa nhị phân là chia nhỏ công việc dựa vào biểu diễn nhị phân của số mũ.

Hãy viết $n$ trong hệ cơ số 2, ví dụ:

$$3^{13} = 3^{1101_2} = 3^8 \cdot 3^4 \cdot 3^1$$

Vì số $n$ có đúng $\lfloor \log_2 n \rfloor + 1$ chữ số trong hệ cơ số 2, ta chỉ cần thực hiện $O(\log n)$ phép nhân, nếu đã biết các lũy thừa $a^1, a^2, a^4, a^8, \dots, a^{2^{\lfloor \log_2 n \rfloor}}$.

Vậy ta chỉ cần biết cách tính nhanh các lũy thừa đó.
May mắn là việc này rất dễ, vì mỗi phần tử trong dãy chính là bình phương của phần tử đứng trước.

$$\begin{align}
3^1 &= 3 \\
3^2 &= \left(3^1\right)^2 = 3^2 = 9 \\
3^4 &= \left(3^2\right)^2 = 9^2 = 81 \\
3^8 &= \left(3^4\right)^2 = 81^2 = 6561
\end{align}$$

Do đó, để có đáp án cuối cùng cho $3^{13}$, ta chỉ cần nhân ba số trong dãy (bỏ qua $3^2$ vì bit tương ứng trong $n$ không được bật):
$3^{13} = 6561 \cdot 81 \cdot 3 = 1594323$

Độ phức tạp cuối cùng của thuật toán là $O(\log n)$: ta phải tính $\log n$ lũy thừa của $a$, rồi thực hiện nhiều nhất $\log n$ phép nhân để thu được đáp án từ chúng.

Cách đệ quy sau đây thể hiện cùng ý tưởng đó:

$$a^n = \begin{cases}
1 &\text{nếu } n == 0 \\
\left(a^{\frac{n}{2}}\right)^2 &\text{nếu } n > 0 \text{ và } n \text{ chẵn}\\
\left(a^{\frac{n - 1}{2}}\right)^2 \cdot a &\text{nếu } n > 0 \text{ và } n \text{ lẻ}\\
\end{cases}$$

## Cài đặt { #implementation }

Trước hết là cách đệ quy, được chuyển trực tiếp từ công thức đệ quy:

```cpp
long long binpow(long long a, long long b) {
    if (b == 0)
        return 1;
    long long res = binpow(a, b / 2);
    if (b % 2)
        return res * res * a;
    else
        return res * res;
}
```

Cách thứ hai thực hiện cùng công việc mà không cần đệ quy.
Nó tính mọi lũy thừa trong một vòng lặp, và nhân những lũy thừa ứng với bit đang bật trong $n$.
Tuy hai cách có độ phức tạp như nhau, cách này chạy nhanh hơn trong thực tế vì không tốn chi phí cho các lời gọi đệ quy.

```cpp
long long binpow(long long a, long long b) {
    long long res = 1;
    while (b > 0) {
        if (b & 1)
            res = res * a;
        a = a * a;
        b >>= 1;
    }
    return res;
}
```

## Ứng dụng { #applications }

### Tính hiệu quả lũy thừa lớn theo modulo { #effective-computation-of-large-exponents-modulo-a-number }

**Bài toán:**
Tính $x^n \bmod m$.
Đây là một phép tính rất thường gặp. Chẳng hạn, nó được dùng khi tính [nghịch đảo modulo](module-inverse.md).

**Lời giải:**
Vì ta biết phép lấy modulo không ảnh hưởng đến phép nhân ($a \cdot b \equiv (a \bmod m) \cdot (b \bmod m) \pmod m$), ta có thể dùng ngay đoạn code cũ, chỉ cần thay mỗi phép nhân bằng phép nhân modulo:

```cpp
long long binpow(long long a, long long b, long long m) {
    a %= m;
    long long res = 1;
    while (b > 0) {
        if (b & 1)
            res = res * a % m;
        a = a * a % m;
        b >>= 1;
    }
    return res;
}
```

**Lưu ý:**
Có thể tăng tốc thuật toán này khi $b >> m$.
Nếu $m$ là số dương và $\gcd(x, m) = 1$, thì  $x^n \equiv x^{n \bmod (m-1)} \pmod{m}$ với $m$ nguyên tố, và $x^n \equiv x^{n \bmod{\phi(m)}} \pmod{m}$ với $m$ là hợp số.
Điều này suy ra trực tiếp từ định lý Fermat nhỏ và định lý Euler, xem chi tiết trong bài về [nghịch đảo modulo](module-inverse.md#fermat-euler).

### Tính hiệu quả số Fibonacci { #effective-computation-of-fibonacci-numbers }

**Bài toán:** Tính số Fibonacci thứ $n$, $F_n$.

**Lời giải:** Xem chi tiết trong [bài về số Fibonacci](fibonacci-numbers.md).
Ở đây ta chỉ điểm qua thuật toán.
Để tính số Fibonacci tiếp theo, ta chỉ cần hai số liền trước, vì $F_n = F_{n-1} + F_{n-2}$.
Ta có thể xây dựng một ma trận $2 \times 2$ mô tả phép biến đổi này:
phép chuyển từ $F_i$ và $F_{i+1}$ sang $F_{i+1}$ và $F_{i+2}$.
Ví dụ, áp dụng phép biến đổi này lên cặp $F_0$ và $F_1$ sẽ biến nó thành $F_1$ và $F_2$.
Do đó, ta có thể nâng ma trận biến đổi này lên lũy thừa $n$ để tìm $F_n$ với độ phức tạp thời gian $O(\log n)$.

### Áp dụng một hoán vị $k$ lần { #applying-a-permutation-k-times }

**Bài toán:** Cho một dãy độ dài $n$. Hãy áp dụng lên nó một hoán vị cho trước $k$ lần.

**Lời giải:** Chỉ cần nâng hoán vị lên lũy thừa $k$ bằng lũy thừa nhị phân, rồi áp dụng kết quả lên dãy. Cách này có độ phức tạp thời gian $O(n \log k)$.

```cpp
vector<int> applyPermutation(vector<int> sequence, vector<int> permutation) {
    vector<int> newSequence(sequence.size());
    for(int i = 0; i < sequence.size(); i++) {
        newSequence[i] = sequence[permutation[i]];
    }
    return newSequence;
}

vector<int> permute(vector<int> sequence, vector<int> permutation, long long k) {
    while (k > 0) {
        if (k & 1) {
            sequence = applyPermutation(sequence, permutation);
        }
        permutation = applyPermutation(permutation, permutation);
        k >>= 1;
    }
    return sequence;
}
```

**Lưu ý:** Bài này có thể giải hiệu quả hơn trong thời gian tuyến tính bằng cách dựng đồ thị hoán vị và xét riêng từng chu trình. Khi đó bạn có thể lấy $k$ modulo độ dài chu trình và tìm vị trí cuối cùng của mỗi số thuộc chu trình đó.

### Áp dụng nhanh một tập phép biến đổi hình học lên một tập điểm { #fast-application-of-a-set-of-geometric-operations-to-a-set-of-points }

**Bài toán:** Cho $n$ điểm $p_i$, hãy áp dụng $m$ phép biến đổi lên từng điểm. Mỗi phép biến đổi có thể là tịnh tiến, co giãn hoặc quay quanh một trục cho trước một góc cho trước. Ngoài ra còn có thao tác "loop" (lặp), áp dụng một danh sách phép biến đổi cho trước $k$ lần (các thao tác "loop" có thể lồng nhau). Bạn cần áp dụng mọi phép biến đổi nhanh hơn $O(n \cdot length)$, trong đó $length$ là tổng số phép biến đổi phải áp dụng (sau khi trải hết các thao tác "loop").

**Lời giải:** Hãy xem các loại phép biến đổi làm thay đổi tọa độ ra sao:

* Phép tịnh tiến: cộng vào mỗi tọa độ một hằng số riêng.
* Phép co giãn: nhân mỗi tọa độ với một hằng số riêng.
* Phép quay: phép biến đổi này phức tạp hơn (ta không đi vào chi tiết ở đây), nhưng mỗi tọa độ mới vẫn biểu diễn được dưới dạng tổ hợp tuyến tính của các tọa độ cũ.

Như bạn thấy, mỗi phép biến đổi đều biểu diễn được dưới dạng một phép toán tuyến tính trên các tọa độ. Vì vậy, một phép biến đổi có thể viết thành ma trận $4 \times 4$ có dạng:

$$\begin{pmatrix}
a_{11} & a_ {12} & a_ {13} & a_ {14} \\
a_{21} & a_ {22} & a_ {23} & a_ {24} \\
a_{31} & a_ {32} & a_ {33} & a_ {34} \\
a_{41} & a_ {42} & a_ {43} & a_ {44}
\end{pmatrix}$$

sao cho khi nhân một vectơ gồm các tọa độ cũ và số 1 với ma trận đó, ta được vectơ mới gồm các tọa độ mới và số 1:

$$\begin{pmatrix} x & y & z & 1 \end{pmatrix} \cdot
\begin{pmatrix}
a_{11} & a_ {12} & a_ {13} & a_ {14} \\
a_{21} & a_ {22} & a_ {23} & a_ {24} \\
a_{31} & a_ {32} & a_ {33} & a_ {34} \\
a_{41} & a_ {42} & a_ {43} & a_ {44}
\end{pmatrix}
 = \begin{pmatrix} x' & y' & z' & 1 \end{pmatrix}$$

(Bạn thắc mắc vì sao lại thêm một tọa độ thứ tư giả tạo? Đó chính là vẻ đẹp của [tọa độ thuần nhất](https://en.wikipedia.org/wiki/Homogeneous_coordinates), thứ được ứng dụng rất nhiều trong đồ họa máy tính. Không có nó, ta không thể cài đặt các phép affine như tịnh tiến bằng một phép nhân ma trận duy nhất, vì phép đó đòi hỏi phải _cộng_ một hằng số vào tọa độ. Phép biến đổi affine trở thành phép biến đổi tuyến tính trong không gian nhiều chiều hơn!)

Dưới đây là vài ví dụ về cách biểu diễn phép biến đổi dưới dạng ma trận:

* Phép tịnh tiến: dịch tọa độ $x$ đi $5$, tọa độ $y$ đi $7$ và tọa độ $z$ đi $9$.

$$\begin{pmatrix}
1 & 0 & 0 & 0 \\
0 & 1 & 0 & 0 \\
0 & 0 & 1 & 0 \\
5 & 7 & 9 & 1
\end{pmatrix}$$

* Phép co giãn: co giãn tọa độ $x$ theo hệ số $10$ và hai tọa độ còn lại theo hệ số $5$.

$$\begin{pmatrix}
10 & 0 & 0 & 0 \\
0 & 5 & 0 & 0 \\
0 & 0 & 5 & 0 \\
0 & 0 & 0 & 1
\end{pmatrix}$$

* Phép quay: quay $\theta$ độ quanh trục $x$ theo quy tắc bàn tay phải (ngược chiều kim đồng hồ).

$$\begin{pmatrix}
1 & 0 & 0 & 0 \\
0 & \cos \theta & -\sin \theta & 0 \\
0 & \sin \theta & \cos \theta & 0 \\
0 & 0 & 0 & 1
\end{pmatrix}$$

Khi mọi phép biến đổi đã được mô tả bằng ma trận, một chuỗi phép biến đổi có thể mô tả bằng tích các ma trận đó, và một "loop" lặp $k$ lần có thể mô tả bằng ma trận nâng lên lũy thừa $k$ (tính được bằng lũy thừa nhị phân trong $O(\log{k})$). Nhờ vậy, trước hết ta tính ma trận biểu diễn toàn bộ các phép biến đổi trong $O(m \log{k})$, sau đó áp dụng nó lên từng điểm trong số $n$ điểm trong $O(n)$, tổng độ phức tạp là $O(n + m \log{k})$.


### Số đường đi độ dài $k$ trong đồ thị { #number-of-paths-of-length-k-in-a-graph }

**Bài toán:** Cho đồ thị có hướng, không trọng số gồm $n$ đỉnh, tìm số đường đi độ dài $k$ từ một đỉnh $u$ bất kỳ đến một đỉnh $v$ bất kỳ khác.

**Lời giải:** Bài toán này được xét chi tiết hơn trong [một bài riêng](../graph/fixed_length_paths.md). Thuật toán là nâng ma trận kề $M$ của đồ thị (ma trận trong đó $m_{ij} = 1$ nếu có cạnh từ $i$ đến $j$, ngược lại bằng $0$) lên lũy thừa $k$. Khi đó $m_{ij}$ là số đường đi độ dài $k$ từ $i$ đến $j$. Độ phức tạp thời gian của lời giải này là $O(n^3 \log k)$.

**Lưu ý:** Cũng trong bài đó, một biến thể khác của bài toán được xét đến: khi các cạnh có trọng số và cần tìm đường đi có trọng số nhỏ nhất chứa đúng $k$ cạnh. Như bài đó chỉ ra, bài toán này cũng giải được bằng cách lũy thừa ma trận kề. Ma trận sẽ chứa trọng số của cạnh từ $i$ đến $j$, hoặc $\infty$ nếu không có cạnh đó.
Thay cho phép nhân hai ma trận thông thường, ta phải dùng một phép toán đã sửa đổi:
thay vì nhân, ta cộng hai giá trị, và thay vì lấy tổng, ta lấy giá trị nhỏ nhất.
Tức là: $result_{ij} = \min\limits_{1\ \leq\ k\ \leq\ n}(a_{ik} + b_{kj})$.

### Biến thể của lũy thừa nhị phân: nhân hai số theo modulo $m$ { #variation-of-binary-exponentiation-multiplying-two-numbers-modulo-m }

**Bài toán:** Nhân hai số $a$ và $b$ theo modulo $m$. $a$ và $b$ nằm vừa trong các kiểu dữ liệu có sẵn, nhưng tích của chúng quá lớn để chứa trong số nguyên 64 bit. Ý tưởng là tính $a \cdot b \pmod m$ mà không dùng số học số lớn.

**Lời giải:** Ta chỉ cần áp dụng thuật toán dựng theo biểu diễn nhị phân mô tả ở trên, nhưng thực hiện phép cộng thay cho phép nhân. Nói cách khác, ta đã "khai triển" phép nhân hai số thành $O (\log m)$ phép cộng và phép nhân đôi (mà về bản chất cũng là một phép cộng).

$$a \cdot b = \begin{cases}
0 &\text{nếu }a = 0 \\
2 \cdot \frac{a}{2} \cdot b &\text{nếu }a > 0 \text{ và }a \text{ chẵn} \\
2 \cdot \frac{a-1}{2} \cdot b + b &\text{nếu }a > 0 \text{ và }a \text{ lẻ}
\end{cases}$$

**Lưu ý:** Bạn có thể giải bài này theo cách khác bằng phép toán số thực dấu phẩy động. Trước tiên tính biểu thức $\frac{a \cdot b}{m}$ bằng số thực rồi ép sang số nguyên không dấu $q$. Lấy $a \cdot b$ trừ đi $q \cdot m$ bằng số học số nguyên không dấu, rồi lấy modulo $m$ để được đáp án. Cách này trông khá thiếu tin cậy, nhưng rất nhanh và rất dễ cài đặt. Xem thêm [tại đây](https://cs.stackexchange.com/questions/77016/modular-multiplication).

## Bài tập luyện tập { #practice-problems }

* [UVa 1230 - MODEX](http://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=24&page=show_problem&problem=3671)
* [UVa 374 - Big Mod](http://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=24&page=show_problem&problem=310)
* [UVa 11029 - Leading and Trailing](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=1970)
* [Codeforces - Parking Lot](http://codeforces.com/problemset/problem/630/I)
* [leetcode - Count good numbers](https://leetcode.com/problems/count-good-numbers/)
* [Codechef - Chef and Riffles](https://www.codechef.com/JAN221B/problems/RIFFLES)
* [Codeforces - Decoding Genome](https://codeforces.com/contest/222/problem/E)
* [Codeforces - Neural Network Country](https://codeforces.com/contest/852/problem/B)
* [Codeforces - Magic Gems](https://codeforces.com/problemset/problem/1117/D)
* [SPOJ - The last digit](http://www.spoj.com/problems/LASTDIG/)
* [SPOJ - Locker](http://www.spoj.com/problems/LOCKER/)
* [LA - 3722 Jewel-eating Monsters](https://vjudge.net/problem/UVALive-3722)
* [SPOJ - Just add it](http://www.spoj.com/problems/ZSUM/)
* [Codeforces - Stairs and Lines](https://codeforces.com/contest/498/problem/E)
