---
tags:
  - Translated
e_maxx_link: factorial_divisors
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/factorial-divisors.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Tìm số mũ lớn nhất $x$ sao cho $k^x$ chia hết $n!$

Cho hai số $n$ và $k$. Hãy tìm số nguyên $x$ lớn nhất sao cho $k^x$ chia hết $n!$.

## Trường hợp $k$ là số nguyên tố {data-toc-label="Prime k"}

Trước tiên, xét trường hợp $k$ là số nguyên tố. Giai thừa có thể viết tường minh như sau:

$$n! = 1 \cdot 2 \cdot 3 \ldots (n-1) \cdot n$$

Lưu ý rằng cứ mỗi phần tử thứ $k$ trong tích lại chia hết cho $k$, tức đóng góp thêm $1$ vào số mũ cần tìm. Có $\Bigl\lfloor\dfrac{n}{k}\Bigr\rfloor$ phần tử như vậy.

Tiếp theo, cứ mỗi phần tử thứ $k^2$ lại chia hết cho $k^2$, tức đóng góp thêm $1$ vào số mũ (lũy thừa $k$ thứ nhất đã được tính ở bước trước). Có $\Bigl\lfloor\dfrac{n}{k^2}\Bigr\rfloor$ phần tử như vậy.

Tiếp tục theo cách đó: với mỗi $i$, cứ mỗi phần tử thứ $k^i$ đóng góp thêm $1$ vào số mũ cần tìm; có $\Bigl\lfloor\dfrac{n}{k^i}\Bigr\rfloor$ phần tử như vậy.

Đáp án cuối cùng là:

$$\Bigl\lfloor\dfrac{n}{k}\Bigr\rfloor + \Bigl\lfloor\dfrac{n}{k^2}\Bigr\rfloor + \ldots + \Bigl\lfloor\dfrac{n}{k^i}\Bigr\rfloor + \ldots$$

Kết quả này còn được gọi là [công thức Legendre](https://en.wikipedia.org/wiki/Legendre%27s_formula). Tổng trên luôn hữu hạn, vì chỉ khoảng $\log_k n$ số hạng đầu là khác 0. Do đó, thuật toán chạy trong $O(\log_k n)$.

### Cài đặt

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

## Trường hợp $k$ là hợp số {data-toc-label="Composite k"}

Không thể áp dụng trực tiếp ý tưởng trên. Thay vào đó, phân tích $k$, viết $k = k_1^{p_1} \cdot \ldots \cdot k_m^{p_m}$. Với mỗi $k_i$, dùng thuật toán đã mô tả ở trên để tìm số lần $k_i$ xuất hiện trong phân tích $n!$; gọi giá trị này là $a_i$. Khi đó, đáp án ứng với $k$ hợp số là:

$$\min_ {i=1 \ldots m} \left\lfloor \dfrac{a_i}{p_i} \right\rfloor$$
