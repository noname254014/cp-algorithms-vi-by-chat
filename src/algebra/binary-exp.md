---
tags:
  - Translated
e_maxx_link: binary_pow
---

# Lũy thừa nhị phân {#binary-exponentiation}

**Lũy thừa nhị phân** (còn gọi là *lũy thừa bằng phép bình phương liên tiếp*) là kỹ thuật tính $a^n$ với $n$ là số nguyên không âm chỉ bằng $O(\log n)$ phép nhân, thay vì $O(n)$ phép nhân như cách làm trực tiếp.

Kỹ thuật này còn có nhiều ứng dụng ngoài các bài toán số học, vì có thể áp dụng cho mọi phép toán thỏa mãn tính **kết hợp** (*associativity*):

$$(X \cdot Y) \cdot Z = X \cdot (Y \cdot Z)$$

Những ví dụ điển hình là phép nhân modulo, phép nhân ma trận và các bài toán khác sẽ được trình bày bên dưới.

## Thuật toán {#algorithm}

Cách tính trực tiếp $a^n$ là nhân $a$ với chính nó $n-1$ lần:

$a^{n} = a \cdot a \cdot \ldots \cdot a$.

Cách này không thực tế khi $a$ hoặc $n$ lớn. Ta có hai đẳng thức quan trọng:

$a^{b+c} = a^b \cdot a^c$ và $a^{2b} = a^b \cdot a^b = (a^b)^2$.

Ý tưởng của lũy thừa nhị phân là chia nhỏ công việc dựa trên biểu diễn nhị phân của số mũ.

Ví dụ, biểu diễn $n$ trong hệ cơ số 2:

$$3^{13} = 3^{1101_2} = 3^8 \cdot 3^4 \cdot 3^1$$

Số $n$ có đúng $\lfloor \log_2 n \rfloor + 1$ bit trong biểu diễn nhị phân. Vì vậy, nếu biết các lũy thừa $a^1, a^2, a^4, a^8, \dots, a^{2^{\lfloor \log_2 n \rfloor}}$, ta chỉ cần $O(\log n)$ phép nhân để tính kết quả.

Ta chỉ còn cần một cách tính nhanh các lũy thừa này. Việc đó khá đơn giản: mỗi phần tử trong dãy chính là bình phương của phần tử đứng trước nó.

$$\begin{align}
3^1 &= 3 \\
3^2 &= \left(3^1\right)^2 = 3^2 = 9 \\
3^4 &= \left(3^2\right)^2 = 9^2 = 81 \\
3^8 &= \left(3^4\right)^2 = 81^2 = 6561
\end{align}$$

Để tính $3^{13}$, ta chỉ cần nhân ba giá trị tương ứng với các bit 1 của số mũ (bỏ qua $3^2$ vì bit tương ứng trong biểu diễn nhị phân của $n$ bằng 0):

$3^{13} = 6561 \cdot 81 \cdot 3 = 1594323$.

Độ phức tạp của thuật toán là $O(\log n)$: ta tính khoảng $\log n$ lũy thừa của $a$, sau đó thực hiện tối đa $\log n$ phép nhân để ghép chúng thành kết quả cuối cùng.

Cùng ý tưởng đó có thể được biểu diễn bằng công thức đệ quy:

$$a^n = \begin{cases}
1 &\text{nếu } n == 0 \\
\left(a^{\frac{n}{2}}\right)^2 &\text{nếu } n > 0 \text{ và } n \text{ chẵn}\\
\left(a^{\frac{n - 1}{2}}\right)^2 \cdot a &\text{nếu } n > 0 \text{ và } n \text{ lẻ}\\
\end{cases}$$

## Cài đặt {#implementation}

Trước tiên là cách cài đặt đệ quy, tương ứng trực tiếp với công thức trên:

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

Cách thứ hai thực hiện cùng công việc nhưng không dùng đệ quy. Thuật toán lần lượt tính các lũy thừa trong một vòng lặp, sau đó nhân vào kết quả những lũy thừa có bit tương ứng trong $n$ bằng 1. Hai cách có cùng độ phức tạp tiệm cận, nhưng cách lặp thường chạy nhanh hơn trong thực tế vì không phải trả chi phí cho các lần gọi hàm đệ quy.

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

## Ứng dụng {#applications}

### Tính nhanh lũy thừa lớn theo modulo {#effective-computation-of-large-exponents-modulo-a-number}

**Bài toán:** Tính $x^n \bmod m$. Đây là phép toán xuất hiện rất thường xuyên, chẳng hạn trong bài toán tìm [nghịch đảo nhân modulo](module-inverse.md).

**Lời giải:** Phép modulo tương thích với phép nhân:

$$a \cdot b \equiv (a \bmod m) \cdot (b \bmod m) \pmod m.$$

Vì vậy, ta có thể giữ nguyên thuật toán lũy thừa nhị phân và thay mỗi phép nhân thông thường bằng phép nhân rồi lấy modulo:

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

**Lưu ý:** Khi $b$ rất lớn so với $m$, ta có thể giảm số mũ trước khi chạy thuật toán. Với $m$ là số nguyên tố và $\gcd(x,m)=1$, theo định lý nhỏ Fermat:

$$x^n \equiv x^{n \bmod (m-1)} \pmod m.$$

Với $m$ hợp số và $\gcd(x,m)=1$, theo định lý Euler:

$$x^n \equiv x^{n \bmod \phi(m)} \pmod m.$$

Bạn có thể xem thêm bài [Nghịch đảo modulo](module-inverse.md#fermat-euler) để biết chi tiết.

### Tính nhanh số Fibonacci {#effective-computation-of-fibonacci-numbers}

**Bài toán:** Tính số Fibonacci thứ $n$, ký hiệu $F_n$.

**Lời giải:** Bài [Dãy Fibonacci](fibonacci-numbers.md) trình bày chi tiết hơn; ở đây ta chỉ tóm tắt ý tưởng. Để tính số Fibonacci tiếp theo, ta chỉ cần hai số đứng trước nó vì $F_n = F_{n-1} + F_{n-2}$. Ta có thể xây dựng một ma trận kích thước $2 \times 2$ mô tả phép chuyển trạng thái từ cặp $(F_i, F_{i+1})$ sang $(F_{i+1}, F_{i+2})$. Chẳng hạn, áp dụng phép biến đổi này lên cặp $(F_0,F_1)$ sẽ thu được $(F_1,F_2)$. Do đó, ta có thể nâng ma trận chuyển trạng thái lên lũy thừa $n$ để tìm $F_n$ trong thời gian $O(\log n)$.

### Áp dụng một hoán vị $k$ lần { data-toc-label='Áp dụng một hoán vị <script type="math/tex">k</script> lần' } {#applying-a-permutation-k-times}

**Bài toán:** Cho một dãy có độ dài $n$. Hãy áp dụng một hoán vị đã cho lên dãy đó $k$ lần.

**Lời giải:** Dùng lũy thừa nhị phân để tính hoán vị lũy thừa $k$, sau đó áp dụng hoán vị thu được lên dãy. Độ phức tạp là $O(n \log k)$.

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

**Lưu ý:** Bài toán này có thể giải nhanh hơn, trong thời gian tuyến tính, bằng cách xây dựng đồ thị hoán vị và xét riêng từng chu trình. Với mỗi chu trình, ta lấy $k$ modulo độ dài chu trình rồi xác định vị trí cuối cùng của từng phần tử trong chu trình đó.

### Áp dụng nhanh một tập phép biến đổi hình học lên các điểm {#fast-application-of-a-set-of-geometric-operations-to-a-set-of-points}

**Bài toán:** Cho $n$ điểm $p_i$ và $m$ phép biến đổi cần áp dụng lên từng điểm. Mỗi phép biến đổi có thể là tịnh tiến, co giãn hoặc quay quanh một trục cho trước với góc cho trước. Ngoài ra còn có thao tác "lặp", tức áp dụng một danh sách phép biến đổi $k$ lần; các thao tác lặp có thể lồng nhau. Hãy thực hiện toàn bộ phép biến đổi nhanh hơn độ phức tạp $O(n \cdot length)$, trong đó $length$ là tổng số phép biến đổi sau khi khai triển tất cả thao tác lặp.

**Lời giải:** Trước hết, xét cách từng loại phép biến đổi tác động lên tọa độ:

- **Tịnh tiến:** cộng một hằng số tương ứng vào từng tọa độ.
- **Co giãn:** nhân từng tọa độ với một hằng số tương ứng.
- **Phép quay:** phức tạp hơn (ta không đi sâu vào đây), nhưng mỗi tọa độ mới vẫn có thể biểu diễn dưới dạng tổ hợp tuyến tính của các tọa độ cũ.

Như vậy, mỗi phép biến đổi đều có thể được biểu diễn bằng một phép biến đổi tuyến tính trên tọa độ. Vì thế, ta có thể mô tả phép biến đổi bằng ma trận $4 \times 4$ có dạng:

$$\begin{pmatrix}
a_{11} & a_ {12} & a_ {13} & a_ {14} \\
a_{21} & a_ {22} & a_ {23} & a_ {24} \\
a_{31} & a_ {32} & a_ {33} & a_ {34} \\
a_{41} & a_ {42} & a_ {43} & a_ {44}
\end{pmatrix}$$

Khi nhân ma trận này với vector chứa tọa độ cũ cùng một tọa độ phụ bằng 1, ta thu được vector tọa độ mới cùng tọa độ phụ bằng 1:

$$\begin{pmatrix} x & y & z & 1 \end{pmatrix} \cdot
\begin{pmatrix}
a_{11} & a_ {12} & a_ {13} & a_ {14} \\
a_{21} & a_ {22} & a_ {23} & a_ {24} \\
a_{31} & a_ {32} & a_ {33} & a_ {34} \\
a_{41} & a_ {42} & a_ {43} & a_ {44}
\end{pmatrix}
 = \begin{pmatrix} x' & y' & z' & 1 \end{pmatrix}$$

Vì sao cần thêm tọa độ thứ tư? Đó là ưu điểm của [tọa độ thuần nhất](https://en.wikipedia.org/wiki/Homogeneous_coordinates), được ứng dụng rộng rãi trong đồ họa máy tính. Nếu không thêm tọa độ này, ta không thể biểu diễn phép biến đổi affine như tịnh tiến bằng một phép nhân ma trận duy nhất, bởi phép tịnh tiến yêu cầu **cộng** một hằng số vào tọa độ. Khi chuyển sang không gian có số chiều cao hơn, phép biến đổi affine trở thành phép biến đổi tuyến tính.

Một số ví dụ về cách biểu diễn các phép biến đổi bằng ma trận:

- **Tịnh tiến:** dịch tọa độ $x$ thêm $5$, tọa độ $y$ thêm $7$ và tọa độ $z$ thêm $9$.

$$\begin{pmatrix}
1 & 0 & 0 & 0 \\
0 & 1 & 0 & 0 \\
0 & 0 & 1 & 0 \\
5 & 7 & 9 & 1
\end{pmatrix}$$

- **Co giãn:** nhân tọa độ $x$ với $10$, hai tọa độ còn lại với $5$.

$$\begin{pmatrix}
10 & 0 & 0 & 0 \\
0 & 5 & 0 & 0 \\
0 & 0 & 5 & 0 \\
0 & 0 & 0 & 1
\end{pmatrix}$$

- **Phép quay:** quay một góc $\theta$ quanh trục $x$ theo quy tắc bàn tay phải (ngược chiều kim đồng hồ).

$$\begin{pmatrix}
1 & 0 & 0 & 0 \\
0 & \cos \theta & -\sin \theta & 0 \\
0 & \sin \theta & \cos \theta & 0 \\
0 & 0 & 0 & 1
\end{pmatrix}$$

Khi đã biểu diễn từng phép biến đổi bằng ma trận, một chuỗi phép biến đổi được biểu diễn bằng tích các ma trận tương ứng. Một thao tác "lặp" $k$ lần tương ứng với việc nâng ma trận lên lũy thừa $k$, có thể tính bằng lũy thừa nhị phân trong $O(\log k)$. Vì vậy, ta tính ma trận đại diện cho toàn bộ phép biến đổi trong $O(m \log k)$, sau đó áp dụng ma trận này lên từng điểm trong $O(n)$. Tổng độ phức tạp là $O(n + m \log k)$.

### Số đường đi có độ dài $k$ trong đồ thị { data-toc-label='Số đường đi có độ dài <script type="math/tex">k</script> trong đồ thị' } {#number-of-paths-of-length-k-in-a-graph}

**Bài toán:** Cho đồ thị có hướng, không trọng số gồm $n$ đỉnh. Với mỗi cặp đỉnh $u,v$, hãy tìm số đường đi có độ dài đúng bằng $k$ từ $u$ đến $v$.

**Lời giải:** Bài toán này được trình bày chi tiết hơn trong [bài viết riêng](../graph/fixed_length_paths.md). Thuật toán nâng ma trận kề $M$ của đồ thị lên lũy thừa $k$. Trong ma trận kề, $m_{ij}=1$ nếu có cạnh từ $i$ đến $j$, ngược lại $m_{ij}=0$. Sau khi nâng lũy thừa, phần tử $m_{ij}$ của ma trận kết quả chính là số đường đi độ dài $k$ từ $i$ đến $j$. Độ phức tạp của cách giải này là $O(n^3 \log k)$.

**Lưu ý:** Bài viết nói trên còn xét một biến thể: các cạnh có trọng số và cần tìm đường đi có tổng trọng số nhỏ nhất trong số những đường đi chứa đúng $k$ cạnh. Bài toán cũng được giải bằng cách nâng lũy thừa ma trận kề. Ma trận ban đầu chứa trọng số cạnh từ $i$ đến $j$; nếu không có cạnh như vậy, giá trị tương ứng là $\infty$. Thay vì phép nhân ma trận thông thường, ta dùng phép toán thay thế: thay phép nhân bằng phép cộng và thay phép cộng bằng phép lấy giá trị nhỏ nhất. Cụ thể:

$$result_{ij} = \min\limits_{1\ \leq\ k\ \leq\ n}(a_{ik} + b_{kj}).$$

### Biến thể của lũy thừa nhị phân: nhân hai số theo modulo $m$ { data-toc-label='Biến thể lũy thừa nhị phân: nhân hai số theo modulo <script type="math/tex">m</script>' } {#variation-of-binary-exponentiation-multiplying-two-numbers-modulo-m}

**Bài toán:** Tính tích của hai số $a$ và $b$ theo modulo $m$. Bản thân $a$ và $b$ nằm trong giới hạn của kiểu dữ liệu số nguyên dựng sẵn, nhưng tích của chúng quá lớn để lưu bằng số nguyên 64 bit. Ta cần tính $a \cdot b \pmod m$ mà không dùng số nguyên độ chính xác tùy ý (*bignum*).

**Lời giải:** Ta áp dụng ý tưởng phân rã nhị phân đã trình bày ở trên, nhưng thay phép nhân bằng phép cộng. Nói cách khác, ta biến phép nhân hai số thành $O(\log m)$ thao tác cộng và nhân đôi (mà về bản chất cũng là phép cộng):

$$a \cdot b = \begin{cases}
0 &\text{nếu }a = 0 \\
2 \cdot \frac{a}{2} \cdot b &\text{nếu }a > 0 \text{ và }a \text{ chẵn} \\
2 \cdot \frac{a-1}{2} \cdot b + b &\text{nếu }a > 0 \text{ và }a \text{ lẻ}
\end{cases}$$

**Lưu ý:** Có thể giải bài toán này theo cách khác bằng phép toán số thực dấu phẩy động. Trước tiên, tính $\frac{a \cdot b}{m}$ bằng số thực rồi ép kiểu thành số nguyên không dấu $q$. Sau đó, dùng phép toán số nguyên không dấu để lấy $a \cdot b - q \cdot m$, rồi lấy modulo $m$ để thu được kết quả. Cách làm này có vẻ thiếu tin cậy, nhưng rất nhanh và dễ cài đặt. Xem thêm [thảo luận này](https://cs.stackexchange.com/questions/77016/modular-multiplication).

## Bài tập luyện tập {#practice-problems}

* [UVa 1230 - MODEX](http://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=24&page=show_problem&problem=3671)
* [UVa 374 - Big Mod](http://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=24&page=show_problem&problem=310)
* [UVa 11029 - Leading and Trailing](https://uva.onlinejudge.org/index.php?option=onlinejudge&page=show_problem&problem=1970)
* [Codeforces - Parking Lot](http://codeforces.com/problemset/problem/630/I)
* [LeetCode - Count Good Numbers](https://leetcode.com/problems/count-good-numbers/)
* [CodeChef - Chef and Riffles](https://www.codechef.com/JAN221B/problems/RIFFLES)
* [Codeforces - Decoding Genome](https://codeforces.com/contest/222/problem/E)
* [Codeforces - Neural Network Country](https://codeforces.com/contest/852/problem/B)
* [Codeforces - Magic Gems](https://codeforces.com/problemset/problem/1117/D)
* [SPOJ - The Last Digit](http://www.spoj.com/problems/LASTDIG/)
* [SPOJ - Locker](http://www.spoj.com/problems/LOCKER/)
* [LA - 3722 Jewel-eating Monsters](https://vjudge.net/problem/UVALive-3722)
* [SPOJ - Just Add It](http://www.spoj.com/problems/ZSUM/)
* [Codeforces - Stairs and Lines](https://codeforces.com/contest/498/problem/E)
