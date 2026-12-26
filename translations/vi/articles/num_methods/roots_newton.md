---
tags:
  - Translated
e_maxx_link: roots_newton
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/num_methods/roots_newton.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Phương pháp Newton để tìm nghiệm

Đây là một phương pháp lặp được Isaac Newton phát minh vào khoảng năm 1664. Tuy nhiên, phương pháp này đôi khi cũng được gọi là phương pháp Raphson, vì Raphson đã phát minh ra cùng thuật toán vài năm sau Newton, nhưng bài viết của ông được công bố sớm hơn nhiều.

Bài toán như sau. Cho phương trình:

$$f(x) = 0$$

Ta muốn giải phương trình. Chính xác hơn, ta muốn tìm một trong các nghiệm của nó (giả sử nghiệm tồn tại). Giả sử $f(x)$ liên tục và khả vi trên một khoảng $[a, b]$.

## Thuật toán

Các tham số đầu vào của thuật toán không chỉ gồm hàm $f(x)$ mà còn gồm xấp xỉ ban đầu — một giá trị $x_0$ nào đó mà thuật toán bắt đầu.

<p align="center">
	<img src="./roots_newton.png" alt="plot_f(x)">
</p>

Giả sử ta đã tính được $x_i$, hãy tính $x_{i+1}$ như sau. Kẻ tiếp tuyến với đồ thị của hàm $f(x)$ tại điểm $x = x_i$, và tìm điểm giao của tiếp tuyến này với trục $x$. $x_{i+1}$ được đặt bằng tọa độ $x$ của điểm tìm được, và ta lặp lại toàn bộ quá trình từ đầu.

Không khó để thu được công thức sau,

$$ x_{i+1} = x_i - \frac{f(x_i)}{f^\prime(x_i)} $$

Trước tiên, ta tính độ dốc $f'(x)$, đạo hàm của $f(x)$, rồi xác định phương trình của tiếp tuyến là,

$$ y - f(x_i) = f'(x_i)(x - x_i) $$ 

Tiếp tuyến cắt trục x tại tọa độ, $y = 0$ và $x = x_{i+1}$,

$$ - f(x_i) = f'(x_i)(x_{i+1} - x_i) $$ 

Bây giờ, giải phương trình ta được giá trị của $x_{i+1}$.

Trực giác mà nói, nếu hàm $f(x)$ là “tốt” (trơn), và $x_i$ đủ gần với nghiệm, thì $x_{i+1}$ sẽ còn gần với nghiệm mong muốn hơn.

Tốc độ hội tụ là bậc hai, nghĩa là — nói một cách tương đối — số chữ số chính xác trong giá trị xấp xỉ $x_i$ tăng gấp đôi sau mỗi vòng lặp.

## Ứng dụng để tính căn bậc hai

Hãy dùng việc tính căn bậc hai làm ví dụ cho phương pháp Newton.

Nếu ta thay $f(x) = x^2 - n$, thì sau khi đơn giản hóa biểu thức, ta được:

$$ x_{i+1} = \frac{x_i + \frac{n}{x_i}}{2} $$

Biến thể đầu tiên điển hình của bài toán là khi cho một số hữu tỉ $n$, và phải tính căn của nó với một độ chính xác `eps` nào đó:

```cpp
double sqrt_newton(double n) {
	const double eps = 1E-15;
	double x = 1;
	for (;;) {
		double nx = (x + n / x) / 2;
		if (abs(x - nx) < eps)
			break;
		x = nx;
	}
	return x;
}
```

Một biến thể phổ biến khác của bài toán là khi ta cần tính căn nguyên (với $n$ không âm cho trước, tìm $x$ lớn nhất sao cho $x^2 \le n$). Ở đây cần thay đổi nhẹ điều kiện dừng của thuật toán, vì có thể xảy ra $x$ bắt đầu “nhảy” quanh đáp án. Vì vậy, ta thêm điều kiện rằng nếu giá trị $x$ đã giảm ở bước trước, và nó cố tăng ở bước hiện tại, thì thuật toán phải dừng.

```cpp
int isqrt_newton(int n) {
	if (n == 0)
		return 0;
	int x = 1;
	bool decreased = false;
	for (;;) {
		int nx = (x + 1LL * n / x) >> 1;
		if (x == nx || nx > x && decreased)
			break;
		decreased = nx < x;
		x = nx;
	}
	return x;
}
```

Cuối cùng, ta được cho biến thể thứ ba — cho trường hợp số học bignum. Vì số $n$ có thể đủ lớn, cần chú ý đến xấp xỉ ban đầu. Rõ ràng, xấp xỉ càng gần nghiệm thì kết quả đạt được càng nhanh. Một cách đơn giản và hiệu quả là lấy xấp xỉ ban đầu là số $2^{\textrm{bits}/2}$, trong đó $\textrm{bits}$ là số bit của số $n$. Dưới đây là mã Java minh họa biến thể này:

```java
public static BigInteger isqrtNewton(BigInteger n) {
	if (n.signum() == 0)
		return BigInteger.ZERO;
	BigInteger a = BigInteger.ONE.shiftLeft(n.bitLength() / 2);
	boolean p_dec = false;
	for (;;) {
		BigInteger b = n.divide(a).add(a).shiftRight(1);
		if (a.compareTo(b) == 0 || a.compareTo(b) < 0 && p_dec)
			break;
		p_dec = a.compareTo(b) > 0;
		a = b;
	}
	return a;
}
```

Ví dụ, mã này chạy trong $60$ mili giây cho $n = 10^{1000}$, và nếu ta bỏ việc chọn xấp xỉ ban đầu cải tiến (chỉ bắt đầu với $1$), thì nó sẽ chạy trong khoảng $120$ mili giây.

## Bài tập
- [UVa 10428 - The Roots](https://uva.onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&category=16&page=show_problem&problem=1369)
