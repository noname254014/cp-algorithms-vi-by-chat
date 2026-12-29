---
tags:
  - Original
---

# Đường tròn bao nhỏ nhất { #minimum-enclosing-circle }

Xét bài toán sau:

!!! example "[Library Checker - Minimum Enclosing Circle](https://judge.yosupo.jp/problem/minimum_enclosing_circle)"

    Bạn được cho $n \leq 10^5$ điểm $p_i=(x_i, y_i)$.

    Đối với mỗi $p_i$, hãy tìm xem nó có nằm trên đường tròn của đường tròn bao nhỏ nhất của $\{p_1,\dots,p_n\}$ hay không.

Ở đây, đường tròn bao nhỏ nhất (MEC) nghĩa là một đường tròn có bán kính nhỏ nhất có thể chứa tất cả $n$ điểm, bên trong đường tròn hoặc trên biên của nó. Bài toán này có một lời giải ngẫu nhiên đơn giản mà thoạt nhìn có vẻ sẽ chạy trong $O(n^3)$, nhưng thực tế hoạt động trong thời gian kỳ vọng $O(n)$.

Để hiểu rõ hơn các lập luận bên dưới, ta nên lưu ý ngay rằng lời giải của bài toán là duy nhất:

??? question "Tại sao MEC là duy nhất?"

    Xét cấu hình sau: Gọi $r$ là bán kính của MEC. Ta vẽ một đường tròn bán kính $r$ xung quanh mỗi điểm $p_1,\dots,p_n$. Về mặt hình học, các tâm của các đường tròn có bán kính $r$ và bao phủ tất cả các điểm $p_1,\dots,p_n$ tạo thành giao của tất cả $n$ đường tròn.

    Bây giờ, nếu giao chỉ là một điểm duy nhất, điều này đã chứng minh rằng nó là duy nhất. Ngược lại, giao là một hình dạng có diện tích khác không, nên ta có thể giảm $r$ đi một chút nhỏ, và vẫn có giao không rỗng, điều này mâu thuẫn với giả định rằng $r$ là bán kính nhỏ nhất có thể của đường tròn bao.

    Với logic tương tự, ta cũng có thể chứng minh tính duy nhất của MEC nếu ta yêu cầu thêm rằng nó đi qua một điểm cụ thể $p_i$ cho trước hoặc hai điểm $p_i$ và $p_j$ (nó cũng duy nhất vì bán kính của nó xác định duy nhất nó).

    Ngoài ra, ta cũng có thể giả sử rằng có hai MEC, và sau đó nhận thấy rằng giao của chúng (đã chứa các điểm $p_1,\dots,p_n$) phải có đường kính nhỏ hơn các đường tròn ban đầu, và do đó có thể được bao bởi một đường tròn nhỏ hơn.

## Thuật toán của Welzl { #welzls-algorithm }

Để ngắn gọn, hãy ký hiệu $\operatorname{mec}(p_1,\dots,p_n)$ là MEC của $\{p_1,\dots,p_n\}$, và đặt $P_i = \{p_1,\dots,p_i\}$.

Thuật toán, ban đầu [được đề xuất](https://doi.org/10.1007/BFb0038202) bởi Welzl năm 1991, diễn ra như sau:

1. Áp dụng một hoán vị ngẫu nhiên cho dãy điểm đầu vào.
2. Duy trì ứng viên hiện tại là MEC $C$, bắt đầu với $C = \operatorname{mec}(p_1, p_2)$.
3. Lặp qua $i=3..n$ và kiểm tra xem $p_i \in C$ hay không.
    1. Nếu $p_i \in C$, điều đó có nghĩa là $C$ là MEC của $P_i$.
    2. Ngược lại, gán $C = \operatorname{mec}(p_i, p_1)$ và lặp qua $j=2..i$ và kiểm tra xem $p_j \in C$ hay không.
        1. Nếu $p_j \in C$, thì $C$ là MEC của $P_j$ trong số các đường tròn đi qua $p_i$.
        2. Ngược lại, gán $C=\operatorname{mec}(p_i, p_j)$ và lặp qua $k=1..j$ và kiểm tra xem $p_k \in C$ hay không.
            1. Nếu $p_k \in C$, thì $C$ là MEC của $P_k$ trong số các đường tròn đi qua $p_i$ và $p_j$.
            2. Ngược lại, $C=\operatorname{mec}(p_i,p_j,p_k)$ là MEC của $P_k$ trong số các đường tròn đi qua $p_i$ và $p_j$.

Ta có thể thấy rằng mỗi mức lồng nhau ở đây có một bất biến cần duy trì (rằng $C$ là MEC trong số các đường tròn cũng đi qua thêm $0$, $1$ hoặc $2$ điểm được cho), và mỗi khi vòng lặp bên trong đóng lại, bất biến của nó trở nên tương đương với bất biến của lần lặp hiện tại của vòng lặp cha của nó. Điều này, đến lượt nó, đảm bảo **tính đúng đắn** của thuật toán nói chung.

Bỏ qua một số chi tiết kỹ thuật, tạm thời, toàn bộ thuật toán có thể được cài đặt trong C++ như sau:

```cpp
struct point {...};

// Is represented by 2 or 3 points on its circumference
struct mec {...};

bool inside(mec const& C, point p) {
    return ...;
}

// Choose some good generator of randomness for the shuffle
mt19937_64 gen(...);
mec enclosing_circle(vector<point> &p) {
    int n = p.size();
    ranges::shuffle(p, gen);
    auto C = mec{p[0], p[1]};
    for(int i = 0; i < n; i++) {
        if(!inside(C, p[i])) {
            C = mec{p[i], p[0]};
            for(int j = 0; j < i; j++) {
                if(!inside(C, p[j])) {
                    C = mec{p[i], p[j]};
                    for(int k = 0; k < j; k++) {
                        if(!inside(C, p[k])) {
                            C = mec{p[i], p[j], p[k]};
                        }
                    }
                }
            }
        }
    }
    return C;
}
```

Bây giờ, có thể dự đoán rằng việc kiểm tra một điểm $p_i$ nằm trong MEC của $2$ hoặc $3$ điểm có thể được thực hiện trong $O(1)$ (ta sẽ thảo luận điều này sau). Nhưng ngay cả khi đó, thuật toán trên có vẻ như sẽ mất $O(n^3)$ trong trường hợp xấu nhất chỉ vì tất cả các vòng lặp lồng nhau. Vậy tại sao ta lại tuyên bố thời gian chạy kỳ vọng tuyến tính? Hãy tìm hiểu!

### Phân tích độ phức tạp { #complexity-analysis }

Đối với vòng lặp trong cùng (trên $k$), rõ ràng thời gian chạy kỳ vọng của nó là $O(j)$ phép toán. Còn vòng lặp trên $j$ thì sao?

Nó chỉ kích hoạt vòng lặp tiếp theo nếu $p_j$ nằm trên biên của MEC của $P_j$ cũng đi qua điểm $i$, _và việc xóa $p_j$ sẽ làm đường tròn nhỏ hơn nữa_. Trong tất cả các điểm của $P_j$, chỉ có thể có tối đa $2$ điểm có tính chất như vậy, vì nếu có nhiều hơn $2$ điểm từ $P_j$ trên biên, điều đó có nghĩa là sau khi xóa bất kỳ điểm nào trong số chúng, vẫn sẽ có ít nhất $3$ điểm trên biên, đủ để xác định duy nhất đường tròn.

Nói cách khác, sau khi xáo trộn ngẫu nhiên ban đầu, có xác suất tối đa $\frac{2}{j}$ rằng ta nhận được một trong hai điểm không may mắn tối đa làm $p_j$. Cộng dồn nó trên tất cả $j$ từ $1$ đến $i$, ta được thời gian chạy kỳ vọng là

$$
\sum\limits_{j=1}^i \frac{2}{j} \cdot O(j) = O(i).
$$

Theo đúng cách tương tự, bây giờ ta cũng có thể chứng minh rằng vòng lặp ngoài cùng có thời gian chạy kỳ vọng $O(n)$.

### Kiểm tra một điểm nằm trong MEC của 2 hoặc 3 điểm { #checking-that-a-point-is-in-the-mec-of-2-or-3-points }

Bây giờ hãy tìm hiểu chi tiết cài đặt của `point` và `mec`. Trong bài toán này, hóa ra đặc biệt hữu ích khi sử dụng [std::complex](https://codeforces.com/blog/entry/22175) làm lớp cho các điểm:

```cpp
using ftype = int64_t;
using point = complex<ftype>;
```

Như lời nhắc, một số phức là số có dạng $x+yi$, trong đó $i^2=-1$ và $x, y \in \mathbb R$. Trong C++, số phức như vậy được biểu diễn bởi một điểm 2 chiều $(x, y)$. Các số phức đã cài đặt các phép toán tuyến tính từng thành phần cơ bản (cộng, nhân với một số thực), nhưng phép nhân và chia của chúng cũng mang ý nghĩa hình học nhất định.

Không đi vào quá nhiều chi tiết, ta sẽ lưu ý tính chất quan trọng nhất cho nhiệm vụ cụ thể này: Nhân hai số phức cộng các góc cực của chúng (đếm từ $Ox$ ngược chiều kim đồng hồ), và lấy liên hợp (tức là đổi $z=x+yi$ thành $\overline{z} = x-yi$) nhân góc cực với $-1$. Điều này cho phép ta phát biểu một số tiêu chuẩn rất đơn giản để xác định xem một điểm $z$ có nằm trong MEC của $2$ hoặc $3$ điểm cụ thể hay không.

#### MEC của 2 điểm { #mec-of-2-points }

Đối với $2$ điểm $a$ và $b$, MEC của chúng chỉ đơn giản là đường tròn có tâm tại $\frac{a+b}{2}$ với bán kính $\frac{|a-b|}{2}$, nói cách khác là đường tròn có $ab$ làm đường kính. Để kiểm tra xem $z$ có nằm trong đường tròn này hay không, ta chỉ cần kiểm tra rằng góc giữa $za$ và $zb$ không phải là góc nhọn.

<center>
<img src="https://upload.wikimedia.org/wikipedia/commons/8/8e/Diameter_angles.svg">
<br>
<i>Các góc trong là tù, các góc ngoài là nhọn và các góc trên đường tròn là vuông</i>
</center>

Tương đương, ta cần kiểm tra rằng

$$
I_0=(b-z)\overline{(a-z)}
$$

không có tọa độ thực dương (tương ứng với các điểm có góc cực nằm giữa $-90^\circ$ và $90^\circ$).

#### MEC của 3 điểm { #mec-of-3-points }

Thêm $z$ vào tam giác $abc$ sẽ biến nó thành một tứ giác. Xét biểu thức sau:

$$
\angle azb + \angle bca
$$

Trong một [tứ giác nội tiếp](https://en.wikipedia.org/wiki/Cyclic_quadrilateral), nếu $c$ và $z$ nằm cùng phía của $ab$, thì các góc bằng nhau, và sẽ cộng lại thành $0^\circ$ khi cộng có dấu (tức là dương nếu ngược chiều kim đồng hồ và âm nếu chiều kim đồng hồ). Tương ứng, nếu $c$ và $z$ nằm ở các phía đối diện, các góc sẽ cộng lại thành $180^\circ$.

<center>
<img src="https://upload.wikimedia.org/wikipedia/commons/3/30/Opposing_inscribed_angles.svg">
<br>
<i>Các góc nội tiếp kề nhau bằng nhau, các góc đối đỉnh bù nhau đến 180 độ</i>
</center>

Theo thuật ngữ số phức, ta có thể lưu ý rằng $\angle azb$ là góc cực của $(b-z)\overline{(a-z)}$ và $\angle bca$ là góc cực của $(a-c)\overline{(b-c)}$. Như vậy, ta có thể kết luận rằng $\angle azb + \angle bca$ là góc cực của

$$
I_1 = (b-z) \overline{(a-z)} (a-c) \overline{(b-c)}
$$

Nếu góc là $0^\circ$ hoặc $180^\circ$, điều đó có nghĩa là phần ảo của $I_1$ là $0$, ngược lại ta có thể suy ra $z$ nằm trong hay ngoài đường tròn bao của $abc$ bằng cách kiểm tra dấu của phần ảo của $I_1$. Phần ảo dương tương ứng với các góc dương, và phần ảo âm tương ứng với các góc âm.

Nhưng cái nào trong số chúng có nghĩa là $z$ nằm trong hay ngoài đường tròn? Như ta đã nhận thấy, có $z$ bên trong đường tròn nhìn chung làm tăng độ lớn của $\angle azb$, trong khi có nó bên ngoài đường tròn làm giảm nó. Như vậy, ta có 4 trường hợp sau:

1. $\angle bca > 0^\circ$, $c$ nằm cùng phía của $ab$ như $z$. Khi đó, $\angle azb < 0^\circ$, và $\angle azb + \angle bca < 0^\circ$ đối với các điểm bên trong đường tròn.
3. $\angle bca < 0^\circ$, $c$ nằm cùng phía của $ab$ như $z$. Khi đó, $\angle azb > 0^\circ$, và $\angle azb + \angle bca > 0^\circ$ đối với các điểm bên trong đường tròn.
2. $\angle bca > 0^\circ$, $c$ nằm ở phía đối diện của $ab$ so với $z$. Khi đó, $\angle azb > 0^\circ$ và $\angle azb + \angle bca > 180^\circ$ đối với các điểm bên trong đường tròn.
4. $\angle bca < 0^\circ$, $c$ nằm ở phía đối diện của $ab$ so với $z$. Khi đó, $\angle azb < 0^\circ$ và $\angle azb + \angle bca < 180^\circ$ đối với các điểm bên trong đường tròn.

Nói cách khác, nếu $\angle bca$ là dương, các điểm bên trong đường tròn sẽ có $\angle azb + \angle bca < 0^\circ$, ngược lại chúng sẽ có $\angle azb + \angle bca > 0^\circ$, giả sử rằng ta chuẩn hóa các góc giữa $-180^\circ$ và $180^\circ$. Điều này, đến lượt nó, có thể được kiểm tra bằng dấu của các phần ảo của $I_2=(a-c)\overline{(b-c)}$ và $I_1 = I_0 I_2$.

**Lưu ý**: Vì ta nhân bốn số phức để có $I_1$, các hệ số trung gian có thể lớn tới $O(A^4)$, trong đó $A$ là độ lớn tọa độ lớn nhất trong đầu vào. Mặt tích cực, nếu đầu vào là số nguyên, cả hai phép kiểm tra trên có thể được thực hiện hoàn toàn bằng số nguyên.

#### Cài đặt { #implementation }

Bây giờ, để thực sự cài đặt phép kiểm tra, ta nên trước tiên quyết định cách biểu diễn MEC. Vì các tiêu chuẩn của ta hoạt động trực tiếp với các điểm, một cách tự nhiên và hiệu quả để làm điều này là nói rằng MEC được biểu diễn trực tiếp dưới dạng một cặp hoặc bộ ba các điểm xác định nó:

```cpp
using mec = variant<
    array<point, 2>,
    array<point, 3>
>;
```

Bây giờ, ta có thể sử dụng `std::visit` để xử lý hiệu quả cả hai trường hợp phù hợp với các tiêu chuẩn trên:

```cpp
/* I < 0 if z inside C,
   I > 0 if z outside C,
   I = 0 if z on the circumference of C */
ftype indicator(mec const& C, point z) {
    return visit([&](auto &&C) {
        point a = C[0], b = C[1];
        point I0 = (b - z) * conj(a - z);
        if constexpr (size(C) == 2) {
            return real(I0);
        } else {
            point c = C[2];
            point I2 = (a - c) * conj(b - c);
            point I1 = I0 * I2;
            return imag(I2) < 0 ? -imag(I1) : imag(I1);
        }
    }, C);
}

bool inside(mec const& C, point p) {
    return indicator(C, p) <= 0;
}

```

Bây giờ, cuối cùng ta có thể đảm bảo rằng mọi thứ hoạt động bằng cách nộp bài toán lên Library Checker: [#308668](https://judge.yosupo.jp/submission/308668).

## Các bài tập { #practice-problems }

- [Library Checker - Minimum Enclosing Circle](https://judge.yosupo.jp/problem/minimum_enclosing_circle)
- [BOI 2002 - Aliens](https://www.spoj.com/problems/ALIENS)
