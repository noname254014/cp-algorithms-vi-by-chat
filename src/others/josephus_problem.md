---
tags:
  - Translated
e_maxx_link: joseph_problem
---

# Bài toán Josephus { #josephus-problem }

## Phát biểu { #statement }

Cho các số tự nhiên $n$ và $k$.
Tất cả các số tự nhiên từ $1$ đến $n$ được viết thành một vòng tròn.
Đầu tiên, đếm số thứ $k$ bắt đầu từ số đầu tiên và xóa nó.
Sau đó $k$ số được đếm bắt đầu từ số tiếp theo và số thứ $k$ lại bị xóa, cứ thế.
Quá trình dừng khi chỉ còn một số.
Yêu cầu tìm số cuối cùng.

Bài toán này được **Flavius Josephus** đặt ra vào thế kỷ thứ 1 (mặc dù trong một phát biểu hơi hẹp hơn: cho $k = 2$).

Bài toán này có thể được giải bằng cách mô phỏng thủ tục.
Mô phỏng vét cạn sẽ chạy trong $O(n^{2})$. Sử dụng [Cây đoạn](../data_structures/segment_tree.md), ta có thể cải thiện nó thành $O(n \log n)$.
Tuy nhiên ta muốn một cách tốt hơn.

## Xây dựng lời giải $O(n)$ { #modeling-a-on-solution }

Ta sẽ cố tìm một quy luật biểu thị đáp án cho bài toán $J_{n, k}$ qua nghiệm của các bài toán trước.

Dùng mô phỏng vét cạn, ta có thể dựng một bảng giá trị, ví dụ như sau:

$$\begin{array}{ccccccccccc}
n\setminus k & 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 \\
1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 \\
2 & 2 & 1 & 2 & 1 & 2 & 1 & 2 & 1 & 2 & 1 \\
3 & 3 & 3 & 2 & 2 & 1 & 1 & 3 & 3 & 2 & 2 \\
4 & 4 & 1 & 1 & 2 & 2 & 3 & 2 & 3 & 3 & 4 \\
5 & 5 & 3 & 4 & 1 & 2 & 4 & 4 & 1 & 2 & 4 \\
6 & 6 & 5 & 1 & 5 & 1 & 4 & 5 & 3 & 5 & 2 \\
7 & 7 & 7 & 4 & 2 & 6 & 3 & 5 & 4 & 7 & 5 \\
8 & 8 & 1 & 7 & 6 & 3 & 1 & 4 & 4 & 8 & 7 \\
9 & 9 & 3 & 1 & 1 & 8 & 7 & 2 & 3 & 8 & 8 \\
10 & 10 & 5 & 4 & 5 & 3 & 3 & 9 & 1 & 7 & 8 \\
\end{array}$$

Và ở đây ta có thể thấy rõ ràng **quy luật** sau:

$$J_{n,k} = \left( (J_{n-1,k} + k - 1) \bmod n \right) + 1$$

$$J_{1,k} = 1$$

Ở đây, việc đánh chỉ số từ 1 khiến công thức hơi rườm rà; nếu thay vào đó bạn đánh số các vị trí từ 0, bạn sẽ thu được một công thức rất thanh lịch:

$$J_{n,k} = (J_{n-1,k} + k) \bmod n$$

Vậy, ta đã tìm được lời giải cho bài toán Josephus, chạy trong $O(n)$ phép toán.

## Cài đặt { #implementation }

**Cài đặt đệ quy** đơn giản (với đánh chỉ số từ 1)

```{.cpp file=josephus_rec}
int josephus(int n, int k) {
    return n > 1 ? (josephus(n-1, k) + k - 1) % n + 1 : 1;
}
```

**Dạng không đệ quy**:

```{.cpp file=josephus_iter}
int josephus(int n, int k) {
    int res = 0;
    for (int i = 1; i <= n; ++i)
  	  res = (res + k) % i;
    return res + 1;
}
```

Công thức này cũng có thể được tìm một cách giải tích.
Ở đây ta lại giả sử đánh chỉ số từ 0.
Sau khi ta xóa số đầu tiên, ta còn $n-1$ số.
Khi ta lặp lại thủ tục, ta sẽ bắt đầu với số ban đầu có chỉ số $k \bmod n$.
$J_{n-1, k}$ sẽ là đáp án cho vòng tròn còn lại, nếu ta bắt đầu đếm tại $0$, nhưng vì ta thực sự bắt đầu tại $k$ nên ta có $J_{n, k} = (J_{n-1,k} + k) \ \bmod n$.

## Xây dựng lời giải $O(k \log n)$ { #modeling-a-ok-log-n-solution }

Với $k$ tương đối nhỏ, ta có thể nghĩ ra lời giải tốt hơn lời giải đệ quy $O(n)$ ở trên.
Nếu $k$ nhỏ hơn nhiều so với $n$, thì ta có thể xóa nhiều số ($\lfloor \frac{n}{k} \rfloor$) trong một lượt mà không phải duyệt qua từng số.
Sau đó ta còn $n - \lfloor \frac{n}{k} \rfloor$ số, và ta bắt đầu với số thứ $(\lfloor \frac{n}{k} \rfloor \cdot k)$.
Vậy ta phải dịch chuyển đi đúng số đó.
Ta có thể nhận thấy rằng $\lfloor \frac{n}{k} \rfloor \cdot k$ đơn giản là $-n \bmod k$.
Và vì ta đã xóa mỗi số thứ $k$, ta phải cộng thêm số lượng các số đã bị xóa đứng trước chỉ số kết quả.
Số lượng đó tính được bằng cách chia chỉ số kết quả cho $k - 1$.

<!-- vi:them -->
> **Ghi chú của người dịch:** $-n \bmod k$ ở đây cần hiểu là $-(n \bmod k)$ lấy theo modulo $n$, vì $\lfloor \frac{n}{k} \rfloor \cdot k = n - (n \bmod k)$.
<!-- /vi:them -->

Ngoài ra, ta cần xử lý trường hợp khi $n$ trở nên nhỏ hơn $k$. Trong trường hợp này, tối ưu ở trên sẽ gây ra vòng lặp vô hạn.

**Cài đặt** (để tiện, với đánh chỉ số từ 0):

```{.cpp file=josephus_fast0}
int josephus(int n, int k) {
    if (n == 1)
        return 0;
    if (k == 1)
        return n-1;
    if (k > n)
        return (josephus(n-1, k) + k) % n;
    int cnt = n / k;
    int res = josephus(n - cnt, k);
    res -= n % k;
    if (res < 0)
        res += n;
    else
        res += res / (k - 1);
    return res;
}
```

Hãy ước lượng **độ phức tạp** của thuật toán này. Lưu ý ngay rằng trường hợp $n < k$ được xử lý bằng lời giải cũ, vốn chạy trong $O(k)$ ở trường hợp này. Bây giờ xét bản thân thuật toán. Thực tế, sau mỗi vòng lặp, thay vì $n$ số, ta còn lại $n \left( 1 - \frac{1}{k} \right)$ số, nên tổng số vòng lặp $x$ của thuật toán có thể được tìm gần đúng từ phương trình sau:

$$ n \left(1 - \frac{1}{k} \right) ^ x = 1, $$

khi lấy logarit ở cả hai vế, ta thu được:

$$\ln n + x \ln \left(1 - \frac{1}{k} \right) = 0,$$ 
$$x = - \frac{\ln n}{\ln \left(1 - \frac{1}{k} \right)},$$

sử dụng khai triển logarit thành chuỗi Taylor, ta thu được ước lượng gần đúng:

$$x \approx k \ln n$$

Như vậy, độ phức tạp của thuật toán thực ra là $O (k \log n)$.

## Lời giải giải tích cho $k = 2$ { #analytical-solution-for-k-2 }

Trong trường hợp đặc biệt này (chính là trường hợp Josephus Flavius đặt ra), bài toán được giải dễ hơn nhiều.

Trong trường hợp $n$ chẵn, ta thấy rằng tất cả các số chẵn sẽ bị gạch đi, và sau đó sẽ còn lại bài toán cho $\frac{n}{2}$, rồi đáp án cho $n$ sẽ được thu từ đáp án cho $\frac{n}{2}$ bằng cách nhân hai và trừ một (bằng cách dịch chuyển vị trí):

$$ J_{2n, 2} = 2 J_{n, 2} - 1 $$

Tương tự, trong trường hợp $n$ lẻ, tất cả các số chẵn sẽ bị gạch đi, sau đó là số đầu tiên, và bài toán cho $\frac{n-1}{2}$ sẽ còn lại, và xét đến sự dịch chuyển của các vị trí, ta thu được công thức thứ hai:

$$J_{2n+1,2} = 2 J_{n, 2} + 1 $$

Ta có thể dùng trực tiếp hệ thức truy hồi này trong cài đặt của mình. Quy luật này có thể được chuyển sang một dạng khác: $J_{n, 2}$ biểu diễn một dãy tất cả các số lẻ, “khởi động lại” từ một mỗi khi $n$ là lũy thừa của hai. Điều này có thể được viết dưới dạng một công thức duy nhất:

$$J_{n, 2} = 1 + 2 \left(n-2^{\lfloor \log_2 n \rfloor} \right)$$

## Lời giải giải tích cho $k > 2$ { #analytical-solution-for-k-2_1 }

Mặc dù bài toán có dạng đơn giản và có rất nhiều bài viết về nó và các bài toán liên quan, một biểu diễn giải tích đơn giản của lời giải bài toán Josephus vẫn chưa được tìm ra. Với $k$ nhỏ, một số công thức được suy ra, nhưng có vẻ tất cả chúng đều khó áp dụng trong thực tế (ví dụ, xem Halbeisen, Hungerbuhler "The Josephus Problem" và Odlyzko, Wilf "Functional iteration and the Josephus problem").
