---
tags:
  - Translated
e_maxx_link: simpson_integrating
---

# Tích phân theo công thức Simpson { #integration-by-simpsons-formula }

Ta sẽ tính giá trị của một tích phân xác định

$$\int_a ^ b f (x) dx$$

Cách giải được mô tả ở đây được công bố trong một trong các luận văn của **Thomas Simpson** vào năm 1743.

## Công thức Simpson { #simpsons-formula }

Gọi $n$ là một số tự nhiên nào đó. Ta chia đoạn tích phân $[a, b]$ thành $2n$ phần bằng nhau:

$$x_i = a + i h, ~~ i = 0 \ldots 2n,$$

$$h = \frac {b-a} {2n}.$$

Bây giờ ta tính riêng tích phân trên mỗi đoạn $[x_ {2i-2}, x_ {2i}]$, $i = 1 \ldots n$, rồi cộng tất cả các giá trị lại.

Vậy, giả sử ta xét đoạn tiếp theo $[x_ {2i-2}, x_ {2i}],  i = 1 \ldots n$. Thay hàm $f(x)$ trên đoạn đó bằng một parabol $P(x)$ đi qua ba điểm của đồ thị $(x_{2i-2}, f(x_{2i-2}))$, $(x_{2i-1}, f(x_{2i-1}))$ và $(x_{2i}, f(x_{2i}))$. Parabol như vậy luôn tồn tại và duy nhất; nó có thể được tìm một cách giải tích.
Chẳng hạn ta có thể dựng nó bằng nội suy đa thức Lagrange.
Việc duy nhất còn lại là lấy tích phân đa thức này.
Nếu bạn làm điều này cho một hàm tổng quát $f$, bạn sẽ nhận được một biểu thức đơn giản đáng ngạc nhiên:

$$\int_{x_ {2i-2}} ^ {x_ {2i}} f (x) ~dx \approx \int_{x_ {2i-2}} ^ {x_ {2i}} P (x) ~dx = \left(f(x_{2i-2}) + 4f(x_{2i-1}) + f(x_{2i})\right)\frac {h} {3} $$

Cộng các giá trị này trên tất cả các đoạn, ta thu được **công thức Simpson** cuối cùng:

$$\int_a ^ b f (x) dx \approx \left(f (x_0) + 4 f (x_1) + 2 f (x_2) + 4f(x_3) + 2 f(x_4) + \ldots + 4 f(x_{2n-1}) + f(x_{2n}) \right)\frac {h} {3} $$

## Sai số { #error }

Với một đoạn Simpson đơn lẻ trên khoảng $[a,b]$, sai số là

$$ -\tfrac{1}{90} \left(\tfrac{b-a}{2}\right)^5 f^{(4)}(\xi)$$

trong đó $\xi$ là một số nào đó giữa $a$ và $b$.

Vậy sai số trên một đoạn đơn tỷ lệ với lũy thừa bậc năm của độ rộng đoạn đó. Trong công thức ghép ở trên, khoảng tích phân được chia thành các đoạn con có độ rộng $2h$. Giả sử đạo hàm bậc bốn vẫn bị chặn, cộng sai số của các đoạn con lại cho ta sai số toàn cục bậc $O((b-a)h^4)$. Quy tắc Simpson đạt thêm một bậc so với ước lượng sai số nội suy đơn giản vì các điểm tại đó hàm dưới dấu tích phân được tính giá trị phân bố đối xứng trong mỗi đoạn con.

## Cài đặt { #implementation }

Ở đây, $f(x)$ là một hàm do người dùng định nghĩa. Số bước $N$ phải là số chẵn.

```cpp
const int N = 1000 * 1000; // number of steps (already multiplied by 2)

double simpson_integration(double a, double b){
    double h = (b - a) / N;
    double s = f(a) + f(b); // a = x_0 and b = x_2n
    for (int i = 1; i <= N - 1; ++i) { // Refer to final Simpson's formula
        double x = a + h * i;
        s += f(x) * ((i & 1) ? 4 : 2);
    }
    s *= h / 3;
    return s;
}
```

## Bài tập { #practice-problems }

* [Latin American Regionals 2012 - Environment Protection](https://matcomgrader.com/problem/9335/environment-protection/)
