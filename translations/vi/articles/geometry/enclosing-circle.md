---
tags:
  - Original
---

> **B?n d?ch:** [B?i g?c](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/geometry/enclosing-circle.md); gi?y ph?p [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Vòng tròn bao quanh tối thiểu

Hãy xem xét vấn đề sau:

!!! ví dụ "[Library Checker - Minimum Enclosing Circle](https://judge.yosupo.jp/problem/minimum_enclosing_circle)"

Bạn được cấp $n \leq 10^5$ điểm $p_i=(x_i, y_i)$.

Đối với mỗi $p_i$, hãy tìm xem nó có nằm trên chu vi của vòng tròn bao quanh nhỏ nhất của $\{p_1,\dots,p_n\}$ hay không.

Ở đây, theo vòng tròn bao quanh tối thiểu (MEC), chúng tôi muốn nói đến một vòng tròn có bán kính tối thiểu có thể chứa tất cả các điểm $n$, bên trong vòng tròn hoặc trên ranh giới của nó. Vấn đề này có một giải pháp ngẫu nhiên đơn giản mà thoạt nhìn có vẻ như nó sẽ chạy trong $O(n^3)$, nhưng thực sự hoạt động trong thời gian dự kiến ​​$O(n)$.

Để hiểu rõ hơn lý do dưới đây, chúng ta cần lưu ý ngay rằng giải pháp cho vấn đề này là duy nhất:

??? câu hỏi "Tại sao MEC là duy nhất?"

Hãy xem xét thiết lập sau: Đặt $r$ là bán kính của MEC. Chúng ta vẽ một đường tròn có bán kính $r$ xung quanh mỗi điểm $p_1,\dots,p_n$. Về mặt hình học, tâm của các đường tròn có bán kính $r$ và bao phủ tất cả các điểm $p_1,\dots,p_n$ tạo thành giao điểm của tất cả các đường tròn $n$.

Bây giờ, nếu giao điểm chỉ là một điểm duy nhất thì điều này đã chứng tỏ rằng nó là duy nhất. Mặt khác, giao điểm là một hình có diện tích khác 0, vì vậy chúng ta có thể giảm $r$ một chút mà vẫn có giao lộ không trống, điều này mâu thuẫn với giả định rằng $r$ là bán kính tối thiểu có thể có của vòng tròn bao quanh.

Với logic tương tự, chúng ta cũng có thể chỉ ra tính duy nhất của MEC nếu chúng ta yêu cầu thêm rằng nó đi qua một điểm cụ thể cho trước $p_i$ hoặc hai điểm $p_i$ và $p_j$ (nó cũng là duy nhất vì bán kính của nó xác định nó một cách duy nhất).

Ngoài ra, chúng ta cũng có thể giả sử rằng có hai MEC và sau đó lưu ý rằng giao điểm của chúng (đã chứa các điểm $p_1,\dots,p_n$) phải có đường kính nhỏ hơn đường tròn ban đầu và do đó có thể được bao phủ bằng một vòng tròn nhỏ hơn.

## Thuật toán Welzl

Để ngắn gọn, hãy ký hiệu $\operatorname{mec}(p_1,\dots,p_n)$ là MEC của $\{p_1,\dots,p_n\}$ và đặt $P_i = \{p_1,\dots,p_i\}$.

Thuật toán, ban đầu là [proposed](https://doi.org/10.1007/BFb0038202) của Welzl vào năm 1991, diễn ra như sau:

1. Áp dụng hoán vị ngẫu nhiên cho chuỗi điểm đầu vào.
2. Duy trì ứng viên hiện tại làm MEC $C$, bắt đầu bằng $C = \operatorname{mec}(p_1, p_2)$.
3. Lặp lại $i=3..n$ và kiểm tra xem $p_i \in C$.
    1. Nếu $p_i \in C$ có nghĩa là $C$ là MEC của $P_i$.
    2. Nếu không, hãy gán $C = \operatorname{mec}(p_i, p_1)$ và lặp lại $j=2..i$ và kiểm tra xem $p_j \in C$.
        1. Nếu $p_j \in C$ thì $C$ là MEC của $P_j$ trong số các vòng tròn đi qua $p_i$.
        2. Nếu không, hãy gán $C=\operatorname{mec}(p_i, p_j)$ và lặp lại $k=1..j$ và kiểm tra xem $p_k \in C$.
            1. Nếu $p_k \in C$ thì $C$ là MEC của $P_k$ trong số các vòng kết nối đi qua $p_i$ và $p_j$.
            2. Mặt khác, $C=\operatorname{mec}(p_i,p_j,p_k)$ là MEC của $P_k$ trong số các vòng kết nối đi qua $p_i$ và $p_j$.

Chúng ta có thể thấy rằng mỗi cấp độ lồng nhau ở đây có một bất biến cần duy trì ($C$ là MEC trong số các vòng tròn cũng đi qua các điểm $0$, $1$ hoặc $2$) và bất cứ khi nào vòng lặp bên trong đóng lại, bất biến của nó sẽ tương đương với bất biến của lần lặp hiện tại của vòng lặp cha. Ngược lại, điều này đảm bảo tính chính xác của toàn bộ thuật toán.

Bỏ qua một số chi tiết kỹ thuật, hiện tại, toàn bộ thuật toán có thể được triển khai trong C++ như sau:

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

Bây giờ, dự kiến ​​rằng việc kiểm tra xem điểm $p_i$ có nằm trong MEC của các điểm $2$ hoặc $3$ có thể được thực hiện trong $O(1)$ hay không (chúng ta sẽ thảo luận vấn đề này sau). Nhưng ngay cả khi đó, thuật toán trên có vẻ như sẽ sử dụng $O(n^3)$ trong trường hợp xấu nhất chỉ vì tất cả các vòng lặp lồng nhau. Vì vậy, tại sao chúng tôi lại xác nhận thời gian chạy dự kiến ​​tuyến tính? Hãy cùng tìm hiểu!

### Phân tích độ phức tạp

Đối với vòng lặp trong cùng (trên $k$), rõ ràng thời gian chạy dự kiến ​​của nó là các hoạt động $O(j)$. Thế còn vòng lặp $j$ thì sao?

Nó chỉ kích hoạt vòng lặp tiếp theo nếu $p_j$ nằm trên ranh giới MEC của $P_j$ cũng đi qua điểm $i$, _và loại bỏ $p_j$ sẽ thu nhỏ vòng tròn hơn nữa_. Trong tất cả các điểm trong $P_j$ chỉ có thể có tối đa $2$ các điểm có thuộc tính như vậy, bởi vì nếu có nhiều hơn $2$ điểm từ $P_j$ trên đường biên, điều đó có nghĩa là sau khi loại bỏ bất kỳ điểm nào trong số chúng, vẫn sẽ có ít nhất $3$ điểm trên đường biên, đủ để xác định duy nhất đường tròn.

Nói cách khác, sau lần xáo trộn ngẫu nhiên ban đầu, có nhiều nhất là $\frac{2}{j}$ xác suất chúng ta nhận được một trong nhiều nhất hai điểm kém may mắn là $p_j$. Tổng hợp tất cả $j$ từ $1$ đến $i$, chúng ta có được thời gian chạy dự kiến ​​của

$$
\sum\limits_{j=1}^i \frac{2}{j} \cdot O(j) = O(i).
$$

Theo cách tương tự, bây giờ chúng ta cũng có thể chứng minh rằng vòng lặp ngoài cùng có thời gian chạy dự kiến ​​là $O(n)$.

### Kiểm tra xem một điểm có nằm trong MEC 2 hoặc 3 điểm không

Bây giờ chúng ta hãy tìm hiểu chi tiết triển khai của `point` và `mec`. Trong vấn đề này, việc sử dụng [std::complex](https://codeforces.com/blog/entry/22175) làm lớp cho điểm hóa ra lại đặc biệt hữu ích:

```cpp
using ftype = int64_t;
using point = complex<ftype>;
```

Xin nhắc lại, số phức là số thuộc loại $x+yi$, trong đó $i^2=-1$ và $x, y \in \mathbb R$. Trong C++, số phức như vậy được biểu thị bằng điểm 2 chiều $(x, y)$. Các số phức đã thực hiện các phép toán tuyến tính theo thành phần cơ bản (cộng, nhân với một số thực), nhưng phép nhân và chia của chúng cũng mang ý nghĩa hình học nhất định.

Không đi sâu vào chi tiết, chúng ta sẽ lưu ý thuộc tính quan trọng nhất cho nhiệm vụ cụ thể này: Nhân hai số phức sẽ cộng các góc cực của chúng (được tính từ $Ox$ ngược chiều kim đồng hồ) và lấy một liên hợp (tức là đổi $z=x+yi$ thành $\overline{z} = x-yi$) sẽ nhân góc cực với $-1$. Điều này cho phép chúng tôi xây dựng một số tiêu chí rất đơn giản để xác định xem một điểm $z$ có nằm trong MEC của các điểm cụ thể $2$ hoặc $3$ hay không.

#### MEC của 2 điểm

Đối với các điểm $2$ $a$ và $b$, MEC của chúng chỉ đơn giản là đường tròn có tâm tại $\frac{a+b}{2}$ với bán kính $\frac{|a-b|}{2}$, nói cách khác là đường tròn có đường kính $ab$. Để kiểm tra xem $z$ có nằm trong vòng tròn này hay không, chúng ta chỉ cần kiểm tra xem góc giữa $za$ và $zb$ có nhọn hay không.

<trung tâm>
<img src="https://upload.wikimedia.org/wikipedia/commons/8/8e/Diameter_angles.svg">
<br>
<i>Góc trong là góc tù, góc ngoài là góc nhọn và góc ở chu vi là góc vuông</i>
</center>

Tương tự, chúng ta cần kiểm tra xem

$$
I_0=(b-z)\overline{(a-z)}
$$

không có tọa độ thực dương (tương ứng với các điểm có góc cực giữa $-90^\circ$ và $90^\circ$).

#### MEC 3 điểm

Thêm $z$ vào tam giác $abc$ sẽ biến tam giác này thành một tứ giác. Hãy xem xét biểu thức sau:

$$
\angle azb + \angle bca
$$

Trong [cyclic quadrilateral](https://en.wikipedia.org/wiki/Cyclic_quadrilateral), nếu $c$ và $z$ nằm cùng một phía với $ab$ thì các góc sẽ bằng nhau và sẽ cộng lại thành $0^\circ$ khi tổng được ký (tức là dương nếu ngược chiều kim đồng hồ và âm nếu theo chiều kim đồng hồ). Tương ứng, nếu $c$ và $z$ ở phía đối diện thì các góc sẽ cộng lại thành $180^\circ$.

<trung tâm>
<img src="https://upload.wikimedia.org/wikipedia/commons/3/30/Opposing_inscribe_angles.svg">
<br>
<i>Các góc kề nhau bằng nhau, các góc đối đỉnh bằng 180 độ</i>
</center>

Xét về số phức, chúng ta có thể lưu ý rằng $\angle azb$ là góc cực của $(b-z)\overline{(a-z)}$ và $\angle bca$ là góc cực của $(a-c)\overline{(b-c)}$. Vì vậy, chúng ta có thể kết luận rằng $\angle azb + \angle bca$ là góc cực của

$$
I_1 = (b-z) \overline{(a-z)} (a-c) \overline{(b-c)}
$$

Nếu góc là $0^\circ$ hoặc $180^\circ$ thì có nghĩa là phần ảo của $I_1$ là $0$, nếu không thì chúng ta có thể suy ra $z$ nằm trong hay ngoài vòng tròn bao quanh $abc$ bằng cách kiểm tra dấu của phần ảo của $I_1$. Phần ảo dương tương ứng với góc dương, phần ảo âm tương ứng với góc âm.

Nhưng cái nào trong số chúng có nghĩa là $z$ nằm trong hay ngoài vòng tròn? Như chúng ta đã nhận thấy, việc có $z$ bên trong vòng tròn thường làm tăng độ lớn của $\angle azb$, trong khi việc đặt nó ở bên ngoài vòng tròn sẽ làm giảm độ lớn của $\angle azb$. Như vậy ta có 4 trường hợp sau:

1. $\angle bca > 0^\circ$, $c$ ở cùng phía của $ab$ với $z$. Sau đó, $\angle azb < 0^\circ$ và $\angle azb + \angle bca < 0^\circ$ cho các điểm bên trong vòng tròn.
3. $\angle bca < 0^\circ$, $c$ ở cùng phía của $ab$ với $z$. Sau đó, $\angle azb > 0^\circ$ và $\angle azb + \angle bca > 0^\circ$ cho các điểm bên trong vòng tròn.
2. $\angle bca > 0^\circ$, $c$ ở phía đối diện của $ab$ đến $z$. Sau đó, $\angle azb > 0^\circ$ và $\angle azb + \angle bca > 180^\circ$ cho các điểm bên trong vòng tròn.
4. $\angle bca < 0^\circ$, $c$ ở phía đối diện của $ab$ đến $z$. Sau đó, $\angle azb < 0^\circ$ và $\angle azb + \angle bca < 180^\circ$ cho các điểm bên trong vòng tròn.

Nói cách khác, nếu $\angle bca$ là dương thì các điểm bên trong đường tròn sẽ có $\angle azb + \angle bca < 0^\circ$, nếu không thì chúng sẽ có $\angle azb + \angle bca > 0^\circ$, giả sử rằng chúng ta chuẩn hóa các góc giữa $-180^\circ$ và $180^\circ$. Ngược lại, điều này có thể được kiểm tra bằng dấu của các phần ảo của $I_2=(a-c)\overline{(b-c)}$ và $I_1 = I_0 I_2$.

**Lưu ý**: Khi chúng ta nhân bốn số phức để có được $I_1$, các hệ số trung gian có thể lớn bằng $O(A^4)$, trong đó $A$ là cường độ tọa độ lớn nhất trong đầu vào. Về mặt tích cực, nếu đầu vào là số nguyên thì cả hai bước kiểm tra ở trên đều có thể được thực hiện hoàn toàn bằng số nguyên.

#### Triển khai

Bây giờ, để thực sự thực hiện việc kiểm tra, trước tiên chúng ta nên quyết định cách thể hiện MEC. Vì tiêu chí của chúng tôi làm việc trực tiếp với các điểm, nên cách tự nhiên và hiệu quả để thực hiện điều này là nói rằng MEC được biểu diễn trực tiếp dưới dạng một cặp hoặc bộ ba điểm xác định nó:

```cpp
using mec = variant<
    array<point, 2>,
    array<point, 3>
>;
```

Bây giờ, chúng ta có thể sử dụng `std::visit` để giải quyết hiệu quả cả hai trường hợp theo tiêu chí trên:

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

Bây giờ, cuối cùng chúng ta có thể đảm bảo rằng mọi thứ đều hoạt động bằng cách gửi vấn đề tới Trình kiểm tra Thư viện: [#308668](https://judge.yosupo.jp/submission/308668).

## Vấn đề thực hành

- [Library Checker - Minimum Enclosing Circle](https://judge.yosupo.jp/problem/minimum_enclosing_circle)
- [BOI 2002 - Aliens](https://www.spoj.com/problems/ALIENS)
