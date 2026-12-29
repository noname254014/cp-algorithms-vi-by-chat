---
tags:
  - Original
---

# Đường tròn bao nhỏ nhất { #minimum-enclosing-circle }

Xét bài toán sau:

!!! example "[Library Checker - Đường tròn bao nhỏ nhất](https://judge.yosupo.jp/problem/minimum_enclosing_circle)"

    Cho $n \leq 10^5$ điểm $p_i=(x_i, y_i)$.

    Với mỗi $p_i$, xác định xem nó có nằm trên đường tròn bao nhỏ nhất của $\{p_1,\dots,p_n\}$ hay không.

Ở đây, đường tròn bao nhỏ nhất (minimum enclosing circle, MEC) là đường tròn có bán kính nhỏ nhất có thể chứa cả $n$ điểm, với các điểm nằm trong đường tròn hoặc trên biên của nó. Bài toán này có một lời giải ngẫu nhiên đơn giản, thoạt nhìn có vẻ chạy trong $O(n^3)$, nhưng thực tế chạy trong thời gian kỳ vọng $O(n)$.

Để hiểu rõ hơn lập luận dưới đây, ta cần lưu ý ngay rằng nghiệm của bài toán là duy nhất:

??? question "Vì sao MEC là duy nhất?"

    Xét thiết lập sau: gọi $r$ là bán kính của MEC. Ta vẽ một đường tròn bán kính $r$ quanh mỗi điểm $p_1,\dots,p_n$. Về hình học, tâm của các đường tròn có bán kính $r$ và bao trùm tất cả các điểm $p_1,\dots,p_n$ tạo thành giao của cả $n$ đường tròn đó.

    Nếu giao này chỉ là một điểm, điều đó đã chứng minh tính duy nhất. Nếu không, giao là một hình có diện tích khác 0, nên ta có thể giảm $r$ đi một chút mà giao vẫn khác rỗng, điều này mâu thuẫn với giả thiết $r$ là bán kính nhỏ nhất có thể của đường tròn bao.

    Với lập luận tương tự, ta cũng chứng minh được tính duy nhất của MEC nếu yêu cầu thêm rằng nó đi qua một điểm $p_i$ cho trước hoặc hai điểm $p_i$ và $p_j$ (trường hợp này cũng duy nhất, vì bán kính xác định duy nhất đường tròn).

    Cách khác, ta cũng có thể giả sử tồn tại hai MEC, rồi nhận thấy giao của chúng (vốn đã chứa các điểm $p_1,\dots,p_n$) phải có đường kính nhỏ hơn các đường tròn ban đầu, do đó có thể được bao bởi một đường tròn nhỏ hơn.

## Thuật toán Welzl { #welzls-algorithm }

Để gọn, ta ký hiệu $\operatorname{mec}(p_1,\dots,p_n)$ là MEC của $\{p_1,\dots,p_n\}$, và đặt $P_i = \{p_1,\dots,p_i\}$.

Thuật toán, do Welzl [đề xuất](https://doi.org/10.1007/BFb0038202) năm 1991, hoạt động như sau:

1. Áp dụng một hoán vị ngẫu nhiên cho dãy điểm đầu vào.
2. Duy trì ứng viên hiện tại là MEC $C$, bắt đầu với $C = \operatorname{mec}(p_1, p_2)$.
3. Duyệt $i=3..n$ và kiểm tra $p_i \in C$.
    1. Nếu $p_i \in C$ thì $C$ là MEC của $P_i$.
    2. Nếu không, gán $C = \operatorname{mec}(p_i, p_1)$ và duyệt $j=2..i$, kiểm tra $p_j \in C$.
        1. Nếu $p_j \in C$ thì $C$ là MEC của $P_j$ trong các đường tròn đi qua $p_i$.
        2. Nếu không, gán $C=\operatorname{mec}(p_i, p_j)$ và duyệt $k=1..j$, kiểm tra $p_k \in C$.
            1. Nếu $p_k \in C$ thì $C$ là MEC của $P_k$ trong các đường tròn đi qua $p_i$ và $p_j$.
            2. Nếu không, $C=\operatorname{mec}(p_i,p_j,p_k)$ là MEC của $P_k$ trong các đường tròn đi qua $p_i$ và $p_j$.

Ta thấy mỗi mức lồng nhau ở đây đều có một bất biến cần duy trì (rằng $C$ là MEC trong các đường tròn cũng đi qua thêm $0$, $1$ hoặc $2$ điểm được cho), và mỗi khi vòng lặp trong kết thúc, bất biến của nó trở nên tương đương với bất biến của lần lặp hiện tại của vòng lặp cha. Điều này, đến lượt nó, đảm bảo _tính đúng đắn_ của toàn bộ thuật toán.

Tạm bỏ qua một số chi tiết kỹ thuật, toàn bộ thuật toán có thể được cài đặt trong C++ như sau:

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

Bây giờ, có thể mong đợi rằng việc kiểm tra một điểm $p_i$ có nằm trong MEC của $2$ hoặc $3$ điểm có thể làm trong $O(1)$ (ta sẽ bàn sau). Nhưng kể cả vậy, thuật toán trên trông như sẽ mất $O(n^3)$ trong trường hợp xấu chỉ vì các vòng lặp lồng nhau. Vậy tại sao ta lại khẳng định thời gian chạy kỳ vọng tuyến tính? Hãy tìm hiểu!

### Phân tích độ phức tạp { #complexity-analysis }

Với vòng lặp trong cùng (duyệt $k$), rõ ràng thời gian chạy kỳ vọng của nó là $O(j)$ phép toán. Còn vòng lặp duyệt $j$ thì sao?

Nó chỉ kích hoạt vòng lặp tiếp theo nếu $p_j$ nằm trên biên của MEC của $P_j$ đồng thời đi qua điểm $i$, _và việc xóa $p_j$ sẽ thu nhỏ đường tròn hơn nữa_. Trong tất cả các điểm của $P_j$ chỉ có thể có nhiều nhất $2$ điểm có tính chất này, vì nếu có hơn $2$ điểm của $P_j$ trên biên, nghĩa là sau khi xóa bất kỳ điểm nào trong số đó, vẫn còn ít nhất $3$ điểm trên biên, đủ để xác định duy nhất đường tròn.

Nói cách khác, sau khi xáo trộn ngẫu nhiên ban đầu, xác suất nhận được một trong tối đa hai điểm xui xẻo làm $p_j$ nhiều nhất là $\frac{2}{j}$. Cộng lại trên mọi $j$ từ $1$ đến $i$, ta được thời gian chạy kỳ vọng

$$
\sum\limits_{j=1}^i \frac{2}{j} \cdot O(j) = O(i).
$$

Hoàn toàn tương tự, ta cũng chứng minh được rằng vòng lặp ngoài cùng có thời gian chạy kỳ vọng $O(n)$.

### Kiểm tra điểm có nằm trong MEC của 2 hay 3 điểm { #checking-that-a-point-is-in-the-mec-of-2-or-3-points }

Giờ ta tìm hiểu chi tiết cài đặt của `point` và `mec`. Trong bài toán này, hóa ra đặc biệt hữu ích khi dùng [std::complex](https://codeforces.com/blog/entry/22175) làm lớp cho các điểm:

```cpp
using ftype = int64_t;
using point = complex<ftype>;
```

Nhắc lại, số phức là số có dạng $x+yi$, trong đó $i^2=-1$ và $x, y \in \mathbb R$. Trong C++, số phức như vậy được biểu diễn bởi một điểm hai chiều $(x, y)$. Các số phức đã cài đặt sẵn các phép toán tuyến tính theo thành phần cơ bản (cộng, nhân với một số thực), nhưng phép nhân và chia của chúng còn mang ý nghĩa hình học nhất định.

Không đi quá sâu, ta sẽ nêu tính chất quan trọng nhất cho bài toán này: Nhân hai số phức sẽ cộng các góc cực của chúng (đếm từ $Ox$ theo chiều ngược kim đồng hồ), còn lấy liên hợp (tức đổi $z=x+yi$ thành $\overline{z} = x-yi$) sẽ nhân góc cực với $-1$. Nhờ đó ta có thể phát biểu một số tiêu chuẩn rất đơn giản để kiểm tra điểm $z$ có nằm trong MEC của $2$ hoặc $3$ điểm cụ thể hay không.

#### MEC của 2 điểm { #mec-of-2-points }

Với $2$ điểm $a$ và $b$, MEC của chúng đơn giản là đường tròn tâm $\frac{a+b}{2}$ bán kính $\frac{|a-b|}{2}$, nói cách khác là đường tròn có $ab$ làm đường kính. Để kiểm tra $z$ có nằm trong đường tròn này không, ta chỉ cần kiểm tra góc giữa $za$ và $zb$ không phải góc nhọn.

<center>
<img src="https://upload.wikimedia.org/wikipedia/commons/8/8e/Diameter_angles.svg">
<br>
<i>Các góc bên trong là góc tù, các góc bên ngoài là góc nhọn và các góc trên đường tròn là góc vuông</i>
</center>

Tương đương, ta cần kiểm tra rằng

$$
I_0=(b-z)\overline{(a-z)}
$$

không có tọa độ thực dương (tương ứng với các điểm có góc cực nằm giữa $-90^\circ$ và $90^\circ$).

#### MEC của 3 điểm { #mec-of-3-points }

Thêm $z$ vào tam giác $abc$ sẽ tạo thành một tứ giác. Xét biểu thức sau:

$$
\angle azb + \angle bca
$$

Trong một [tứ giác nội tiếp](https://en.wikipedia.org/wiki/Cyclic_quadrilateral), nếu $c$ và $z$ nằm cùng một phía của $ab$, thì hai góc bằng nhau, và khi cộng có dấu sẽ bằng $0^\circ$ (tức dương nếu ngược chiều kim đồng hồ và âm nếu theo chiều kim đồng hồ). Ngược lại, nếu $c$ và $z$ nằm ở hai phía đối diện, hai góc sẽ cộng lại bằng $180^\circ$.

<center>
<img src="https://upload.wikimedia.org/wikipedia/commons/3/30/Opposing_inscribed_angles.svg">
<br>
<i>Các góc nội tiếp kề nhau bằng nhau, các góc đối nhau bù nhau thành 180 độ</i>
</center>

Theo số phức, ta có thể nhận thấy $\angle azb$ là góc cực của $(b-z)\overline{(a-z)}$ và $\angle bca$ là góc cực của $(a-c)\overline{(b-c)}$. Do đó, ta kết luận $\angle azb + \angle bca$ là góc cực của

$$
I_1 = (b-z) \overline{(a-z)} (a-c) \overline{(b-c)}
$$

Nếu góc bằng $0^\circ$ hoặc $180^\circ$, nghĩa là phần ảo của $I_1$ bằng $0$; ngược lại, ta có thể suy ra $z$ nằm trong hay ngoài đường tròn bao của $abc$ bằng cách kiểm tra dấu của phần ảo của $I_1$. Phần ảo dương tương ứng với góc dương, phần ảo âm tương ứng với góc âm.

Nhưng trường hợp nào tương ứng với $z$ nằm trong, trường hợp nào nằm ngoài đường tròn? Như đã nhận thấy, khi $z$ nằm trong đường tròn thì độ lớn của $\angle azb$ nhìn chung tăng lên, còn khi nằm ngoài thì giảm xuống. Như vậy, ta có 4 trường hợp sau:

1. $\angle bca > 0^\circ$, $c$ cùng phía của $ab$ với $z$. Khi đó, $\angle azb < 0^\circ$, và $\angle azb + \angle bca < 0^\circ$ với các điểm nằm trong đường tròn.
3. $\angle bca < 0^\circ$, $c$ cùng phía của $ab$ với $z$. Khi đó, $\angle azb > 0^\circ$, và $\angle azb + \angle bca > 0^\circ$ với các điểm nằm trong đường tròn.
2. $\angle bca > 0^\circ$, $c$ ở phía đối diện của $ab$ so với $z$. Khi đó, $\angle azb > 0^\circ$ và $\angle azb + \angle bca > 180^\circ$ với các điểm nằm trong đường tròn.
4. $\angle bca < 0^\circ$, $c$ ở phía đối diện của $ab$ so với $z$. Khi đó, $\angle azb < 0^\circ$ và $\angle azb + \angle bca < 180^\circ$ với các điểm nằm trong đường tròn.

Nói cách khác, nếu $\angle bca$ dương, các điểm nằm trong đường tròn sẽ có $\angle azb + \angle bca < 0^\circ$; ngược lại chúng sẽ có $\angle azb + \angle bca > 0^\circ$, giả sử ta chuẩn hóa các góc về khoảng $-180^\circ$ đến $180^\circ$. Điều này, đến lượt nó, có thể kiểm tra bằng dấu của phần ảo của $I_2=(a-c)\overline{(b-c)}$ và $I_1 = I_0 I_2$.

**Lưu ý**: Vì ta nhân bốn số phức để có $I_1$, các hệ số trung gian có thể lớn tới $O(A^4)$, trong đó $A$ là trị tuyệt đối tọa độ lớn nhất trong đầu vào. Mặt tích cực là, nếu đầu vào là số nguyên, cả hai phép kiểm tra trên đều có thể làm hoàn toàn bằng số nguyên.

#### Cài đặt { #implementation }

Giờ, để thực sự cài đặt phép kiểm tra, trước hết ta cần quyết định biểu diễn MEC như thế nào. Vì các tiêu chuẩn của ta làm việc trực tiếp với các điểm, một cách tự nhiên và hiệu quả là coi MEC được biểu diễn trực tiếp bởi một cặp hoặc ba điểm xác định nó:

```cpp
using mec = variant<
    array<point, 2>,
    array<point, 3>
>;
```

Giờ, ta có thể dùng `std::visit` để xử lý hiệu quả cả hai trường hợp theo các tiêu chuẩn trên:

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

Giờ, ta cuối cùng có thể chắc chắn mọi thứ hoạt động bằng cách nộp bài lên Library Checker: [#308668](https://judge.yosupo.jp/submission/308668).

## Bài tập { #practice-problems }

- [Library Checker - Đường tròn bao nhỏ nhất](https://judge.yosupo.jp/problem/minimum_enclosing_circle)
- [BOI 2002 - Aliens](https://www.spoj.com/problems/ALIENS)
