---
tags:
  - Translated
e_maxx_link: binary_pow
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/binary-exp.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Lũy thừa nhị phân

Lũy thừa nhị phân (còn gọi là lũy thừa bằng bình phương liên tiếp) là thủ thuật tính $a^n$, với $n$ là số nguyên không âm, chỉ bằng $O(\log n)$ phép nhân (thay vì $O(n)$ phép nhân như cách làm ngây thơ).

Thuật toán này còn có ứng dụng quan trọng trong nhiều bài toán không liên quan trực tiếp đến số học, vì có thể dùng nó với mọi phép toán có tính **kết hợp**:

$$(X \cdot Y) \cdot Z = X \cdot (Y \cdot Z)$$

Rõ ràng, tính chất này áp dụng cho phép nhân modulo, phép nhân ma trận và các bài toán khác sẽ được trình bày bên dưới.

## Thuật toán

Cách tính $a$ lũy thừa $n$ ngây thơ là nhân $a$ với chính nó $n - 1$ lần: $a^{n} = a \cdot a \cdot \ldots \cdot a$. Tuy nhiên, cách này không thực tế khi $a$ hoặc $n$ lớn.

Ta có $a^{b+c} = a^b \cdot a^c$ và $a^{2b} = a^b \cdot a^b = (a^b)^2$.

Ý tưởng của lũy thừa nhị phân là chia nhỏ phép tính dựa trên biểu diễn nhị phân của số mũ.

Ví dụ, viết $n$ trong hệ cơ số 2:

$$3^{13} = 3^{1101_2} = 3^8 \cdot 3^4 \cdot 3^1$$

Vì số $n$ có đúng $\lfloor \log_2 n \rfloor + 1$ chữ số trong hệ nhị phân, ta chỉ cần thực hiện $O(\log n)$ phép nhân nếu đã biết các lũy thừa $a^1, a^2, a^4, a^8, \dots, a^{2^{\lfloor \log_2 n \rfloor}}$.

Ta chỉ cần tìm cách tính nhanh các lũy thừa đó.
Việc này rất đơn giản vì mỗi phần tử trong dãy bằng bình phương của phần tử ngay trước nó:

$$\begin{align}
3^1 &= 3 \\
3^2 &= \left(3^1\right)^2 = 3^2 = 9 \\
3^4 &= \left(3^2\right)^2 = 9^2 = 81 \\
3^8 &= \left(3^4\right)^2 = 81^2 = 6561
\end{align}$$

Để tính kết quả cuối cùng của $3^{13}$, ta chỉ cần nhân ba lũy thừa trong số đó (bỏ qua $3^2$ vì bit tương ứng trong $n$ bằng $0$):
$3^{13} = 6561 \cdot 81 \cdot 3 = 1594323$.

Độ phức tạp cuối cùng của thuật toán là $O(\log n)$: ta tính $\log n$ lũy thừa của $a$, sau đó cần nhiều nhất $\log n$ phép nhân để kết hợp chúng thành kết quả.

Cách tiếp cận đệ quy sau cũng thể hiện cùng ý tưởng:

$$a^n = \begin{cases}
1 &\text{if } n == 0 \\
\left(a^{\frac{n}{2}}\right)^2 &\text{if } n > 0 \text{ and } n \text{ even}\\
\left(a^{\frac{n - 1}{2}}\right)^2 \cdot a &\text{if } n > 0 \text{ and } n \text{ odd}\\
\end{cases}$$

## Cài đặt

Trước tiên là cách đệ quy, chuyển trực tiếp từ công thức đệ quy:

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

Cách thứ hai thực hiện cùng phép tính nhưng không dùng đệ quy.
Thuật toán tính các lũy thừa trong một vòng lặp và nhân những lũy thừa ứng với bit bằng $1$ trong $n$.
Hai cách có cùng độ phức tạp, nhưng cách này thường nhanh hơn vì không phải chịu chi phí của các lời gọi đệ quy.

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

## Ứng dụng

### Tính hiệu quả lũy thừa lớn theo modulo

**Bài toán:** Tính $x^n \bmod m$.
Đây là phép toán rất thường gặp, chẳng hạn trong quá trình tính [nghịch đảo nhân modulo](module-inverse.md).

**Lời giải:**
Toán tử modulo tương thích với phép nhân ($a \cdot b \equiv (a \bmod m) \cdot (b \bmod m) \pmod m$), nên có thể dùng trực tiếp mã trên và thay mỗi phép nhân bằng phép nhân modulo:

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

**Lưu ý:** Có thể tăng tốc thuật toán khi $b >> m$, tức là khi $b$ lớn hơn nhiều so với $m$.
Nếu $m$ là số dương và $\gcd(x, m) = 1$, thì với $m$ nguyên tố, $x^n \equiv x^{n \bmod (m-1)} \pmod{m}$; còn với $m$ hợp số, $x^n \equiv x^{n \bmod{\phi(m)}} \pmod{m}$.
Điều này suy ra trực tiếp từ định lý nhỏ Fermat và định lý Euler. Xem thêm bài [Nghịch đảo modulo](module-inverse.md#fermat-euler).

### Tính hiệu quả số Fibonacci

**Bài toán:** Tính số Fibonacci thứ $n$, ký hiệu $F_n$.

**Lời giải:** Xem chi tiết trong bài [Dãy Fibonacci](fibonacci-numbers.md).
Ở đây ta chỉ trình bày khái quát thuật toán.
Để tính số Fibonacci tiếp theo, chỉ cần hai số đứng trước nó, vì $F_n = F_{n-1} + F_{n-2}$.
Ta có thể dựng một ma trận $2 \times 2$ mô tả phép biến đổi này: chuyển cặp $F_i$ và $F_{i+1}$ thành $F_{i+1}$ và $F_{i+2}$.
Ví dụ, áp dụng phép biến đổi cho cặp $F_0$ và $F_1$ sẽ cho cặp $F_1$ và $F_2$.
Do đó, ta có thể lũy thừa ma trận chuyển trạng thái này lên $n$ để tính $F_n$ với độ phức tạp $O(\log n)$.

### Áp dụng một hoán vị $k$ lần { data-toc-label='Áp dụng một hoán vị <script type="math/tex">k</script> lần' }

**Bài toán:** Cho một dãy có độ dài $n$. Hãy áp dụng một hoán vị cho dãy đó $k$ lần.

**Lời giải:** Dùng lũy thừa nhị phân để nâng hoán vị lên lũy thừa $k$, rồi áp dụng kết quả cho dãy. Độ phức tạp là $O(n \log k)$.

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

**Lưu ý:** Có thể giải bài toán này hiệu quả hơn, trong thời gian tuyến tính, bằng cách dựng đồ thị hoán vị và xét riêng từng chu trình.
Sau đó, tính $k$ modulo độ dài chu trình rồi tìm vị trí cuối cùng của từng phần tử thuộc chu trình đó.

### Áp dụng nhanh một tập phép biến đổi hình học lên một tập điểm

**Bài toán:** Cho $n$ điểm $p_i$, hãy áp dụng $m$ phép biến đổi lên mỗi điểm.
Mỗi phép biến đổi có thể là tịnh tiến, co giãn hoặc quay quanh một trục cho trước theo một góc cho trước.
Ngoài ra còn có phép toán “vòng lặp”, áp dụng một danh sách phép biến đổi cho trước $k$ lần (các vòng lặp có thể lồng nhau).
Cần thực hiện tất cả phép biến đổi nhanh hơn $O(n \cdot length)$, trong đó $length$ là tổng số phép biến đổi sau khi khai triển các vòng lặp.

**Lời giải:** Trước tiên, xét cách mỗi loại phép biến đổi làm thay đổi tọa độ:

* Phép tịnh tiến: cộng một hằng số riêng vào từng tọa độ.
* Phép co giãn: nhân từng tọa độ với một hằng số riêng.
* Phép quay: phép biến đổi phức tạp hơn (ta không đi sâu ở đây), nhưng mỗi tọa độ mới vẫn có thể biểu diễn thành tổ hợp tuyến tính của các tọa độ cũ.

Như vậy, mỗi phép biến đổi có thể được biểu diễn dưới dạng phép biến đổi tuyến tính trên tọa độ, tức là một ma trận $4 \times 4$:

$$\begin{pmatrix}
a_{11} & a_ {12} & a_ {13} & a_ {14} \\
a_{21} & a_ {22} & a_ {23} & a_ {24} \\
a_{31} & a_ {32} & a_ {33} & a_ {34} \\
a_{41} & a_ {42} & a_ {43} & a_ {44}
\end{pmatrix}$$

Khi nhân ma trận này với vectơ chứa các tọa độ cũ cùng một tọa độ đơn vị, ta thu được vectơ mới chứa các tọa độ mới cùng tọa độ đơn vị:

$$\begin{pmatrix} x & y & z & 1 \end{pmatrix} \cdot
\begin{pmatrix}
a_{11} & a_ {12} & a_ {13} & a_ {14} \\
a_{21} & a_ {22} & a_ {23} & a_ {24} \\
a_{31} & a_ {32} & a_ {33} & a_ {34} \\
a_{41} & a_ {42} & a_ {43} & a_ {44}
\end{pmatrix}
 = \begin{pmatrix} x' & y' & z' & 1 \end{pmatrix}$$

(Vì sao lại thêm tọa độ thứ tư giả định? Đó là ưu điểm của [tọa độ thuần nhất](https://en.wikipedia.org/wiki/Homogeneous_coordinates), được ứng dụng rộng rãi trong đồ họa máy tính. Nếu không có tọa độ này, ta không thể cài đặt các phép biến đổi affine như phép tịnh tiến bằng một phép nhân ma trận duy nhất, vì phép tịnh tiến cần _cộng_ một hằng số vào các tọa độ. Trong không gian có số chiều cao hơn, phép biến đổi affine trở thành phép biến đổi tuyến tính.)

Dưới đây là một số ví dụ biểu diễn phép biến đổi bằng ma trận:

* Phép tịnh tiến: dịch tọa độ $x$ đi $5$, tọa độ $y$ đi $7$ và tọa độ $z$ đi $9$.

$$\begin{pmatrix}
1 & 0 & 0 & 0 \\
0 & 1 & 0 & 0 \\
0 & 0 & 1 & 0 \\
5 & 7 & 9 & 1
\end{pmatrix}$$

* Phép co giãn: nhân tọa độ $x$ với $10$ và hai tọa độ còn lại với $5$.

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

Khi mỗi phép biến đổi đã được biểu diễn bằng một ma trận, chuỗi phép biến đổi có thể được biểu diễn bằng tích các ma trận đó. Một “vòng lặp” gồm $k$ lần lặp được biểu diễn bằng ma trận lũy thừa $k$ (có thể tính bằng lũy thừa nhị phân trong $O(\log{k})$).
Như vậy, có thể tính ma trận biểu diễn toàn bộ phép biến đổi trong $O(m \log{k})$, rồi áp dụng ma trận đó lên từng điểm trong $O(n)$, đạt tổng độ phức tạp $O(n + m \log{k})$.

### Số đường đi độ dài $k$ trong đồ thị { data-toc-label='Số đường đi độ dài <script type="math/tex">k</script> trong đồ thị' }

**Bài toán:** Cho đồ thị có hướng, không trọng số gồm $n$ đỉnh. Hãy tìm số đường đi độ dài $k$ từ một đỉnh bất kỳ $u$ đến một đỉnh bất kỳ $v$.

**Lời giải:** Bài toán này được trình bày chi tiết hơn trong [một bài viết riêng](../graph/fixed_length_paths.md).
Thuật toán lũy thừa ma trận kề $M$ của đồ thị (ma trận có $m_{ij} = 1$ nếu có cạnh từ $i$ đến $j$, và bằng $0$ nếu không có cạnh) lên lũy thừa $k$.
Khi đó, $m_{ij}$ là số đường đi độ dài $k$ từ $i$ đến $j$.
Độ phức tạp thời gian của lời giải là $O(n^3 \log k)$.

**Lưu ý:** Bài viết đó cũng xét một biến thể: các cạnh có trọng số và cần tìm đường đi có trọng số nhỏ nhất gồm chính xác $k$ cạnh.
Như bài viết đã trình bày, bài toán này cũng được giải bằng cách lũy thừa ma trận kề.
Ma trận sẽ chứa trọng số cạnh từ $i$ đến $j$, hoặc $\infty$ nếu không có cạnh như vậy.
Thay vì phép nhân ma trận thông thường, cần dùng phép toán đã sửa đổi: thay phép nhân bằng phép cộng và thay phép cộng bằng phép lấy giá trị nhỏ nhất.
Cụ thể: $result_{ij} = \min\limits_{1\ \leq\ k\ \leq\ n}(a_{ik} + b_{kj})$.

### Biến thể lũy thừa nhị phân: nhân hai số modulo $m$ { data-toc-label='Biến thể lũy thừa nhị phân: nhân hai số modulo <script type="math/tex">m</script>' }

**Bài toán:** Nhân hai số $a$ và $b$ modulo $m$.
$a$ và $b$ vừa với các kiểu dữ liệu dựng sẵn, nhưng tích của chúng không vừa với số nguyên 64 bit.
Ta cần tính $a \cdot b \pmod m$ mà không dùng số học số lớn.

**Lời giải:** Áp dụng cách dựng nhị phân đã trình bày ở trên, nhưng thay các phép nhân bằng phép cộng.
Nói cách khác, ta “khai triển” phép nhân hai số thành $O(\log m)$ thao tác cộng và nhân với hai (mà thực chất cũng là phép cộng):

$$a \cdot b = \begin{cases}
0 &\text{if }a = 0 \\
2 \cdot \frac{a}{2} \cdot b &\text{if }a > 0 \text{ and }a \text{ even} \\
2 \cdot \frac{a-1}{2} \cdot b + b &\text{if }a > 0 \text{ and }a \text{ odd}
\end{cases}$$

**Lưu ý:** Có thể giải bài toán này theo cách khác bằng phép toán số thực dấu phẩy động.
Trước tiên, tính biểu thức $\frac{a \cdot b}{m}$ bằng số thực dấu phẩy động rồi ép kiểu kết quả thành số nguyên không dấu $q$.
Tiếp theo, dùng phép toán số nguyên không dấu tính $a \cdot b - q \cdot m$, rồi lấy modulo $m$ để tìm đáp án.
Cách giải này có vẻ không đáng tin cậy, nhưng chạy rất nhanh và dễ cài đặt.
Xem [tại đây](https://cs.stackexchange.com/questions/77016/modular-multiplication) để biết thêm chi tiết.

## Bài tập thực hành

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
