---
tags:
  - Translated
e_maxx_link: factorial_divisors
---

# Tìm số mũ của một ước trong giai thừa { #finding-power-of-factorial-divisor }

Cho hai số $n$ và $k$. Hãy tìm số nguyên $x$ lớn nhất sao cho $k^x$ là ước của $n!$.

## $k$ nguyên tố { #prime-k data-toc-label="k nguyên tố" }

Trước hết xét trường hợp $k$ nguyên tố. Biểu thức tường minh của giai thừa là

$$n! = 1 \cdot 2 \cdot 3 \ldots (n-1) \cdot n$$

Để ý rằng trong tích này, mỗi phần tử thứ $k$ đều chia hết cho $k$, tức là đóng góp thêm $+1$ vào đáp số; số phần tử như vậy là $\Bigl\lfloor\dfrac{n}{k}\Bigr\rfloor$.

Tiếp theo, mỗi phần tử thứ $k^2$ đều chia hết cho $k^2$, tức là đóng góp thêm một $+1$ nữa vào đáp số (lũy thừa bậc nhất của $k$ đã được tính ở đoạn trước). Số phần tử như vậy là $\Bigl\lfloor\dfrac{n}{k^2}\Bigr\rfloor$.

Cứ tiếp tục như vậy, với mỗi $i$, mỗi phần tử thứ $k^i$ lại đóng góp thêm $+1$ vào đáp số, và có $\Bigl\lfloor\dfrac{n}{k^i}\Bigr\rfloor$ phần tử như vậy.

Đáp số cuối cùng là

$$\Bigl\lfloor\dfrac{n}{k}\Bigr\rfloor + \Bigl\lfloor\dfrac{n}{k^2}\Bigr\rfloor + \ldots + \Bigl\lfloor\dfrac{n}{k^i}\Bigr\rfloor + \ldots$$

Kết quả này còn được gọi là [công thức Legendre](https://en.wikipedia.org/wiki/Legendre%27s_formula).
Tổng này dĩ nhiên là hữu hạn, vì chỉ có khoảng $\log_k n$ số hạng đầu tiên khác 0. Do đó thời gian chạy của thuật toán này là $O(\log_k n)$.

### Cài đặt { #implementation }

```cpp

int fact_pow (int n, int k) {
	int res = 0;
	while (n) {
		n /= k;
		res += n;
	}
	return res;
}

```

## $k$ hợp số { #composite-k data-toc-label="k hợp số" }

Không thể áp dụng trực tiếp ý tưởng trên. Thay vào đó, ta phân tích $k$ ra thừa số, biểu diễn nó dưới dạng $k = k_1^{p_1} \cdot \ldots \cdot k_m^{p_m}$. Với mỗi $k_i$, ta tìm số lần nó xuất hiện trong $n!$ bằng thuật toán mô tả ở trên, và gọi giá trị này là $a_i$. Đáp số cho $k$ hợp số là

$$\min_ {i=1 \ldots m} \left\lfloor \dfrac{a_i}{p_i} \right\rfloor$$
