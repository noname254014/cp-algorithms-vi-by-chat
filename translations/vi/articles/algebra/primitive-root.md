---
tags:
  - Translated
e_maxx_link: primitive_root
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/primitive-root.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).


# Căn nguyên thủy

## Định nghĩa

Trong số học modulo, số $g$ được gọi là `căn nguyên thủy modulo n` nếu mọi số nguyên tố cùng nhau với $n$ đồng dư với một lũy thừa của $g$ modulo $n$. Cụ thể, $g$ là `căn nguyên thủy modulo n` khi và chỉ khi với mọi số nguyên $a$ thỏa mãn $\gcd(a, n) = 1$, tồn tại số nguyên $k$ sao cho:

$g^k \equiv a \pmod n$.

Khi đó, $k$ được gọi là `chỉ số` hoặc `logarit rời rạc` của $a$ theo cơ số $g$ modulo $n$. $g$ cũng được gọi là `phần tử sinh` của nhóm nhân các số nguyên modulo $n$.

Đặc biệt, nếu $n$ là số nguyên tố thì các lũy thừa của căn nguyên thủy lần lượt tạo ra mọi số từ $1$ đến $n-1$.

## Điều kiện tồn tại

Căn nguyên thủy modulo $n$ tồn tại khi và chỉ khi một trong các điều kiện sau đúng:

* $n$ bằng 1, 2 hoặc 4; hoặc
* $n$ là lũy thừa của một số nguyên tố lẻ, tức $(n = p^k)$; hoặc
* $n$ bằng hai lần lũy thừa của một số nguyên tố lẻ, tức $(n = 2 \cdot p^k)$.

Định lý này do Gauss chứng minh năm 1801.

## Mối liên hệ với hàm phi Euler

Cho $g$ là căn nguyên thủy modulo $n$. Có thể chứng minh rằng số nguyên dương nhỏ nhất $k$ sao cho $g^k \equiv 1 \pmod n$ bằng $\phi(n)$. Mệnh đề đảo cũng đúng; ta sẽ dùng tính chất này để tìm căn nguyên thủy.

Hơn nữa, nếu căn nguyên thủy modulo $n$ tồn tại thì số căn nguyên thủy modulo $n$ bằng $\phi(\phi(n))$.

## Thuật toán tìm căn nguyên thủy

Một thuật toán ngây thơ là xét mọi số trong đoạn $[1, n-1]$, rồi kiểm tra từng số có phải căn nguyên thủy hay không bằng cách tính mọi lũy thừa của nó và xem chúng có đôi một khác nhau không. Thuật toán này có độ phức tạp $O(g \cdot n)$ nên quá chậm. Trong phần này, ta trình bày thuật toán nhanh hơn dựa trên một số định lý quen thuộc.

Theo phần trước, nếu số nguyên dương nhỏ nhất $k$ sao cho $g^k \equiv 1 \pmod n$ bằng $\phi(n)$ thì $g$ là căn nguyên thủy. Theo định lý Euler, với mọi số $a$ nguyên tố cùng nhau với $n$, ta có $a ^ { \phi (n) } \equiv 1 \pmod n$. Vì vậy, để kiểm tra $g$ có phải căn nguyên thủy hay không, chỉ cần kiểm tra $g^d \not \equiv 1 \pmod n$ với mọi $d < \phi(n)$. Tuy nhiên, cách này vẫn quá chậm.

Theo định lý Lagrange, cấp của mỗi số khả nghịch modulo $n$ là một ước của $\phi(n)$. Do đó, chỉ cần kiểm tra mọi ước thực sự $d \mid \phi(n)$ và xác nhận $g^d \not \equiv 1 \pmod n$. Cách này đã nhanh hơn đáng kể, nhưng vẫn có thể cải thiện.

Phân tích $\phi(n) = p_1 ^ {a_1} \cdots p_s ^ {a_s}$. Ta chứng minh rằng trong thuật toán vừa nêu, chỉ cần xét các giá trị $d$ có dạng $\frac { \phi (n) } {p_j}$. Thật vậy, với mọi ước thực sự $d$ của $\phi(n)$, hiển nhiên tồn tại $j$ sao cho $d \mid \frac { \phi (n) } {p_j}$, tức $d \cdot k = \frac { \phi (n) } {p_j}$. Nếu $g^d \equiv 1 \pmod n$, ta sẽ có:

$g ^ { \frac { \phi (n)} {p_j} } \equiv g ^ {d \cdot k} \equiv (g^d) ^k \equiv 1^k \equiv 1 \pmod n$.

Nói cách khác, trong các số có dạng $\frac {\phi (n)} {p_i}$ sẽ có ít nhất một số không thỏa điều kiện.

Như vậy, ta có thuật toán hoàn chỉnh để tìm căn nguyên thủy:

* Trước tiên, tính $\phi(n)$ và phân tích thừa số của nó.
* Sau đó, lần lượt xét các số $g \in [1, n]$. Với mỗi số, để kiểm tra nó có phải căn nguyên thủy hay không, ta thực hiện:

    * Tính mọi giá trị $g ^ { \frac { \phi (n) } {p_i}} \pmod n$.
    * Nếu mọi giá trị tính được đều khác 1 thì $g$ là căn nguyên thủy.

Thời gian chạy của thuật toán là $O(Ans \cdot \log \phi (n) \cdot \log n)$ (giả sử $\phi(n)$ có $\log \phi(n)$ ước).

Dựa trên [giả thuyết Riemann tổng quát](http://en.wikipedia.org/wiki/Generalized_Riemann_hypothesis), Shoup (1990, 1992) chứng minh rằng có thể chọn căn nguyên thủy $g$ sao cho $g = O(\log^6 p)$.

## Cài đặt

Đoạn mã sau giả sử modulo `p` là số nguyên tố. Để áp dụng cho mọi giá trị `p`, cần bổ sung bước tính $\phi(p)$.

```cpp
int powmod (int a, int b, int p) {
	int res = 1;
	while (b)
		if (b & 1)
			res = int (res * 1ll * a % p),  --b;
		else
			a = int (a * 1ll * a % p),  b >>= 1;
	return res;
}
 
int generator (int p) {
	vector<int> fact;
	int phi = p-1,  n = phi;
	for (int i=2; i*i<=n; ++i)
		if (n % i == 0) {
			fact.push_back (i);
			while (n % i == 0)
				n /= i;
		}
	if (n > 1)
		fact.push_back (n);
 
	for (int res=2; res<=p; ++res) {
		bool ok = true;
		for (size_t i=0; i<fact.size() && ok; ++i)
			ok &= powmod (res, phi / fact[i], p) != 1;
		if (ok)  return res;
	}
	return -1;
}
```
